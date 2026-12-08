#!/usr/bin/env python3
"""Materialize the exact hash-bound one-row successor, leaving parent bytes intact."""
import csv, hashlib, io, json, pathlib, subprocess, sys
here=pathlib.Path(__file__).resolve().parent
base=(here / "../../stage3a2/stage3a2-owner-approved-closeout-0078").resolve()
prior=(here / "../stage3a3-tier1-0079").resolve()
sha=lambda b:hashlib.sha256(b).hexdigest()
m=json.loads((here/"manifest-0080.json").read_text())
assert sha((base/"manifest-0078.json").read_bytes())==m["base_manifest_sha256"]
assert sha((prior/"checkpoint-0079.json").read_bytes())==m["parent_checkpoint_sha256"]
subprocess.run([sys.executable,str(base/"reassemble.py")],cwd=base,check=True)
p=base/"working-stage3a-ledger.csv"
b=p.read_bytes()
d=json.loads((here/"historical-neutral-delta.json").read_text())
assert sha(b)==d["parent_ledger_sha256"]==m["parent_ledger_sha256"]
old=d["old_row"].encode()
new=d["new_row"].encode()
assert sha(old)==d["old_row_sha256"]
assert sha(new)==d["new_row_sha256"]
assert b.count(old)==1
out=b.replace(old,new,1)
assert sha(out)==d["successor_ledger_sha256"]==m["ledger_sha256"]
before=list(csv.DictReader(io.StringIO(b.decode())))
after=list(csv.DictReader(io.StringIO(out.decode())))
assert len(before)==len(after)==1011
diff=[(a,z) for a,z in zip(before,after) if a!=z]
assert len(diff)==1
a,z=diff[0]
assert a["research_game_id"]==z["research_game_id"]==d["research_game_id"]
assert {k for k in a if a[k]!=z[k]}==set(d["fields_changed"])
assert (z["site_type"],z["city"],z["state"],z["country"],z["venue_key"],z["venue_id"],z["curated_venue_name"])==("NEUTRAL","Las Vegas","NV","USA","","","")
assert len([r for r in after if r["game_type"]=="REGULAR_SEASON" and r["site_type"]=="NEUTRAL"])==1
assert len([r for r in after if r["game_type"]=="POSTSEASON"])==18
(here/"working-stage3a-ledger.csv").write_bytes(out)
print("PASS",sha(out))
