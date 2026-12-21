#!/usr/bin/env python3
"""Temporary exact-scope execution for Control Center issue 864. Not a PR member."""
import base64, csv, hashlib, io, json, subprocess, sys, zipfile
from pathlib import Path

MAIN = "b6523f6fc3d087fdcdbb9e489452dd661d4d4ed4"
CONTROL = "4f88f1004fa1ca5b6417acf1040babdb74ba7b3e"
TARGET = "95523a1f837bac2154a826df1358cc0278f5a8fc"
TRANSPORT = "a8b3ace9c4d5c22e81ad64b3125cce5966e29fa4"
DEST = "maintenance/uab-cbbg-0021529"
GID = "CBBG-0021529"
CANON = "data/canonical/games.csv"
PUBLIC = "site/data/teams/tennessee.json"
OLD = b"CBBG-0021529,1983-1984,1983-12-30,EXACT,tennessee,uab,66,84,uab,0,NEUTRAL,,,,Honolulu,,REGULAR_SEASON,,,,PROVISIONAL,"
NEW = OLD.replace(b",Honolulu,,", b",Honolulu,HI,")
def git(*args):
    return subprocess.check_output(["git", *args])
def need(ok, msg):
    if not ok:
        raise SystemExit("STOP: " + msg)
def live(ref):
    rows = git("ls-remote", "origin", "refs/heads/" + ref).decode().splitlines()
    need(len(rows) <= 1, "unexpected ref multiplicity")
    return rows[0].split()[0] if rows else None
def authenticate():
    need(live("main") == MAIN, "main drift")
    need(live("control/remote-implementation") == CONTROL, "control drift")
    need(live("data/uab-onboarding") == TARGET, "UAB target drift")
    git("fetch", "--no-tags", "origin", CONTROL, TRANSPORT)
    s = json.loads(git("show", CONTROL + ":.remote-implementation/control-state.json"))
    need(s["lifecycle_state"] == "IDLE" and s["transaction_state"] == "COMPLETE" and s["recovery_required"] is False and s["current_sequence"] == 1165, "control not safe")
    need(not any(v for k,v in s.items() if k.startswith("active_")), "active lock")
    need(s["last_operation"]["remote_stage2_opponent_display_equivalence"] == "PASS" and s["last_operation"]["target_sha"] == TARGET, "predecessor mismatch")
def evidence():
    z = base64.b64decode(git("show", TRANSPORT + ":uab-freeze-0037.part-0000.b64"), validate=True)
    need(hashlib.sha256(z).hexdigest() == "e6e9396d8f38697ce26361941f7f1859be11713533b7dff66116485155b3dcd0", "Freeze hash")
    with zipfile.ZipFile(io.BytesIO(z)) as f:
        data = list(csv.DictReader(io.StringIO(f.read("source-games.csv").decode("utf-8-sig"))))
    need(len(data) == 1553, "Freeze count")
    rows = [x for x in data if x["source_game_id"] == "UAB-R0166"]
    need(len(rows) == 1, "Freeze game multiplicity")
    row = rows[0]
    need(all(row[k] == v for k,v in {"normalized_opponent_key":"tennessee","game_date":"1983-12-29","team_score":"84","opponent_score":"66","curated_site_type":"NEUTRAL","city":"Honolulu","state":"HI","curated_venue_name":""}.items()), "Freeze evidence drift")
    need("Rainbow Classic" in row["site_research_basis"], "accepted locality provenance")
    sys.path.insert(0, str(Path("tools").resolve()))
    from game_assertion_store import read_game_assertions
    _, assertions = read_game_assertions(Path.cwd())
    hits = [a for a in assertions if a.get("canonical_game_id") == GID]
    need(bool(hits), "missing existing assertion")
    print("EXISTING_ASSERTIONS", json.dumps(hits, ensure_ascii=False))
    ten = [a for a in hits if a.get("source_program_key") == "tennessee" and a.get("source_game_id") == "TENRAW-01573"]
    need(len(ten) == 1, "Tennessee assertion missing or ambiguous")
    need(ten[0].get("city") == "Honolulu" and ten[0].get("state","") in ("","HI"), "Tennessee assertion locality conflict")
    need(all(a.get("city","") in ("","Honolulu") and a.get("state","") in ("","HI") for a in hits), "conflicting existing assertion geography")
    print("PASS: immutable UAB Freeze and existing assertions support Honolulu, HI; existing evidence left unchanged")
def apply():
    need(git("rev-parse","HEAD").decode().strip() == MAIN, "runtime not exact main")
    need(not git("status","--porcelain"), "dirty runtime")
    authenticate()
    evidence()
    path = Path(CANON)
    before = path.read_bytes()
    need(before.count(OLD) == 1, "exact canonical before row mismatch")
    after = before.replace(OLD, NEW, 1)
    need(after.count(NEW) == 1 and len(after) == len(before)+2, "unexpected byte delta")
    path.write_bytes(after)
    subprocess.run([sys.executable,"tools/build_site_data.py","--apply"],check=True)
    paths = set(git("diff","--name-only").decode().splitlines())
    need(paths == {CANON,PUBLIC}, "changed path mismatch: "+repr(paths))
    need(path.read_bytes() == git("show",MAIN+":"+CANON).replace(OLD,NEW,1), "canonical bytes mismatch")
    old = json.loads(git("show",MAIN+":"+PUBLIC))
    new = json.loads(Path(PUBLIC).read_bytes())
    game = [g for g in old["games"] if g["canonical_game_id"] == GID]
    need(len(game) == 1 and game[0]["site_city"] is None and game[0]["site_state"] is None and game[0]["venue_id"] is None, "published predecessor mismatch")
    game[0]["site_city"], game[0]["site_state"] = "Honolulu","HI"
    need(old == new, "published semantic diff exceeds city/state on exact game")
    subprocess.run([sys.executable,"tools/validate_data.py"],check=True)
    subprocess.run([sys.executable,"tools/check_site_data_freshness.py"],check=True)
    git("-c","core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol","diff","--check")
    git("add","--",CANON,PUBLIC)
    tree = git("write-tree").decode().strip()
    print("EXACT_CANDIDATE_TREE="+tree)
    authenticate()
    return tree
def main():
    mode = sys.argv[1]
    need(mode in ("prepare","verify"), "mode")
    tree = apply()
    if mode == "prepare":
        subprocess.run([sys.executable,"-m","unittest","discover","-s","tests"],check=True)
        authenticate()
        need(live(DEST) is None, "maintenance branch already exists")
        git("config","user.name","github-actions[bot]")
        git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
        git("commit","-m","Repair only CBBG-0021529 missing Hawaii state (authorized issue #864)")
        sha = git("rev-parse","HEAD").decode().strip()
        need(git("rev-parse","HEAD^{tree}").decode().strip() == tree, "tree drift")
        need(git("rev-list","--parents","-n","1","HEAD").decode().split() == [sha,MAIN], "candidate parent mismatch")
        git("push","--force-with-lease=refs/heads/"+DEST+":","origin","HEAD:refs/heads/"+DEST)
        need(live(DEST) == sha, "candidate publication mismatch")
        print("EXACT_MAINTENANCE_CANDIDATE="+sha)
    else:
        sha = live(DEST)
        need(bool(sha), "candidate absent")
        git("fetch","--no-tags","origin",sha)
        need(git("rev-list","--parents","-n","1",sha).decode().split() == [sha,MAIN], "candidate parent mismatch")
        need(git("rev-parse",sha+"^{tree}").decode().strip() == tree, "independent candidate tree mismatch")
        need(set(git("diff","--name-only",MAIN,sha).decode().splitlines()) == {CANON,PUBLIC}, "candidate scope mismatch")
        authenticate()
        need(live(DEST) == sha, "candidate moved")
        print("INDEPENDENT_EXACT_CANDIDATE_VERIFICATION=PASS "+sha+" "+tree)
if __name__ == "__main__":
    main()
