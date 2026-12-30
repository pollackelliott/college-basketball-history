import csv, hashlib, json, os, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path("research/cornell")
OUT = Path("cornell-source-capture")
BASE = "c29deec900c2281659e671985c0f8b336ddb464c"
PARENT = "4dc0e8651443880fc4b5bc69ef177d24995e03d1"
HOST = "https://cornellbigred.com"
PREFIX = HOST + "/sports/mens-basketball/schedule/"
BOOK = HOST + "/sports/2023/4/13/mens-basketball-record-book.aspx"
DORMANCY = HOST + "/news/2020/11/12/general-ivy-league-outlines-intercollegiate-athletics-plans-no-competition-for-winter-sports.aspx"
PARENTS = ["stage1-source-sample-0001.json", "stage1-source-rows-0002.json", "stage1-source-rows-0003.json", "stage1-checkpoint-0003.json", "stage1-source-inventory-0001.json", "stage4-authoring/institutional-scope.json"]

def sha(b): return hashlib.sha256(b).hexdigest()
def dump(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def season(y): return str(y)+"-"+(str(y+1) if (y+1)%100==0 else str((y+1)%100).zfill(2))
SEASONS = [season(y) for y in range(1898,2026)]
EXPECTED = {s: PREFIX+s for s in SEASONS}
EXPECTED.update({"record-book": BOOK, "dormancy-announcement": DORMANCY})

# Extract source row and summary blocks without assigning game identity, site type or inclusion.
class Parser(HTMLParser):
    void = set("area base br col embed hr img input link meta param source track wbr".split())
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack=[]; self.rows=[]; self.summaries=[]; self.titles=[]; self.active=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); classes=set(a.get("class","").split())
        if tag in self.void: return
        depth=len(self.stack); self.stack.append(tag)
        row = ("sidearm-schedule-game" in classes and tag in ("li","tr","div","article"))
        summary = bool(classes & {"sidearm-schedule-record", "sidearm-schedule-records", "sidearm-schedule-record-container", "sidearm-schedule-summary"})
        if row or summary or tag in ("h1","title"):
            kind="row" if row else "summary" if summary else "title"
            self.active.append({"depth":depth,"kind":kind,"text":[],"fields":[],"classes":sorted(classes)})
        for capture in self.active:
            if capture["kind"]=="row":
                field_classes=[c for c in classes if c.startswith("sidearm-schedule-game-")]
                if field_classes:
                    capture["fields"].append({"depth":depth,"classes":sorted(field_classes),"text":[]})
    def handle_startendtag(self, tag, attrs): pass
    def handle_data(self, data):
        if any(t in ("script","style") for t in self.stack): return
        v=" ".join(data.split())
        if not v: return
        for c in self.active:
            c["text"].append(v)
            for f in c["fields"]:
                if 0 <= f["depth"] < len(self.stack): f["text"].append(v)
    def handle_endtag(self, tag):
        if tag not in self.stack: return
        idx=len(self.stack)-1-self.stack[::-1].index(tag)
        # Field captures end when their element closes; retain already completed field text.
        for c in self.active:
            for f in c["fields"]:
                if f["depth"] >= idx: f["depth"] = -1_000_000
        # inactive fields are excluded in handle_data via positive-depth test below
        self.stack=self.stack[:idx]
        keep=[]
        for c in self.active:
            if c["depth"]>=idx:
                obj={"literal_text":" ".join(c["text"]),"classes":c["classes"],
                     "fields":[{"classes":f["classes"],"literal_text":" ".join(f["text"])} for f in c["fields"]]}
                (self.rows if c["kind"]=="row" else self.summaries if c["kind"]=="summary" else self.titles).append(obj)
            else: keep.append(c)
        self.active=keep

def parse(raw):
    p=Parser(); p.feed(raw.decode("utf-8",errors="replace")); p.close()
    return {"titles":p.titles,"summaries":p.summaries,"rows":p.rows}

def parent_check():
    cp=read(ROOT/PARENTS[3]); assert cp["checkpoint"]=="0003" and cp["research_base_sha"]==BASE and cp["stage1_complete"] is False
    rows=sum([read(ROOT/p) for p in PARENTS[:3]],[])
    assert len(rows)==141 and len({x["source_row_id"] for x in rows})==141
    assert {x["season"] for x in rows}==set(SEASONS[:11])
    return {p:sha((ROOT/p).read_bytes()) for p in PARENTS}

def fetch(url, path):
    attempts=[]
    for i in range(3):
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"Cornell historical basketball research (noncommercial archival collection)","Accept":"text/html,application/xhtml+xml","Accept-Encoding":"identity"})
            with urllib.request.urlopen(req,timeout=25) as r:
                b=r.read(12*1024*1024+1)
                if len(b)>12*1024*1024: raise ValueError("response exceeds 12 MiB")
                status=r.status; final=r.geturl(); headers=dict(r.headers.items())
            path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(b)
            attempts.append({"status":status,"final_url":final})
            return {"status":status,"final_url":final,"headers":headers,"attempts":attempts,"path":path.relative_to(OUT).as_posix(),"sha256":sha(b),"bytes":len(b)}
        except urllib.error.HTTPError as e:
            b=e.read(1024*1024)
            path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(b)
            attempts.append({"status":e.code,"final_url":e.geturl(),"error":str(e)})
            if e.code not in (429,500,502,503,504) or i==2:
                return {"status":e.code,"final_url":e.geturl(),"attempts":attempts,"path":path.relative_to(OUT).as_posix(),"sha256":sha(b),"bytes":len(b)}
            retry=e.headers.get("Retry-After","")
            if retry.isdigit() and int(retry)>60: break
            time.sleep(max(5*(i+1),int(retry) if retry.isdigit() else 0))
        except Exception as e:
            attempts.append({"error":type(e).__name__+": "+str(e)})
            if i<2: time.sleep(3*(i+1))
    result={"status":None,"attempts":attempts}
    if path.exists(): result.update(path=path.relative_to(OUT).as_posix(),sha256=sha(path.read_bytes()),bytes=path.stat().st_size)
    return result

def collect():
    assert len(SEASONS)==128 and len(EXPECTED)==130
    assert SEASONS[1]=="1899-1900" and SEASONS[-1]=="2025-26"
    parent=parent_check()
    OUT.mkdir(exist_ok=True)
    pages={}
    for key,url in EXPECTED.items():
        p=OUT/"raw"/(key+".html")
        e=fetch(url,p); e["requested_url"]=url; e["retrieved_utc"]=datetime.now(timezone.utc).isoformat()
        if e["status"]==200:
            parsed=parse(p.read_bytes())
            q=OUT/"literal"/(key+".json"); dump(q,parsed)
            e.update(literal_path=q.relative_to(OUT).as_posix(),literal_sha256=sha(q.read_bytes()),row_count=len(parsed["rows"]))
        pages[key]=e
        print(key,e["status"],e.get("row_count"),flush=True)
        time.sleep(0.75)
    # Persist existing accepted source candidates byte-for-byte, without overwriting.
    for name in PARENTS:
        dest=OUT/"parent"/name; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes((ROOT/name).read_bytes())
    files={p.relative_to(OUT).as_posix():{"sha256":sha(p.read_bytes()),"bytes":p.stat().st_size} for p in sorted(OUT.rglob("*")) if p.is_file()}
    manifest={"kind":"CORNELL_SOURCE_ACQUISITION_V1","research_base_sha":BASE,"parent_checkpoint_commit":PARENT,"request_sha":os.environ["GITHUB_SHA"],"calendar_slots":128,"expected_active_seasons":127,"dormant_season":"2020-21","parent_rows":141,"parent_hashes":parent,"pages":pages,"files":files}
    dump(OUT/"manifest.json",manifest)

def verify():
    parent=parent_check()
    m=read(OUT/"manifest.json"); errors=[]
    def check(ok, message):
        if not ok: errors.append(message)
    check(m["kind"]=="CORNELL_SOURCE_ACQUISITION_V1" and m["research_base_sha"]==BASE and m["parent_checkpoint_commit"]==PARENT and m["request_sha"]==os.environ["GITHUB_SHA"],"request binding")
    check(m["parent_hashes"]==parent and m["parent_rows"]==141,"parent hash/count")
    check(set(m["pages"])==set(EXPECTED),"page population")
    check(m["calendar_slots"]==128 and m["expected_active_seasons"]==127 and m["dormant_season"]=="2020-21","calendar metadata")
    actual={p.relative_to(OUT).as_posix() for p in OUT.rglob("*") if p.is_file()}-{"manifest.json"}
    check(actual==set(m["files"]),"manifest member population")
    for name,meta in m["files"].items():
        p=OUT/name; check(p.is_file() and sha(p.read_bytes())==meta["sha256"] and p.stat().st_size==meta["bytes"],"member integrity: "+name)
    for name,digest in parent.items():
        p=OUT/"parent"/name; check(p.is_file() and sha(p.read_bytes())==digest,"parent member: "+name)
    counts={}; failures=[]
    for key,url in EXPECTED.items():
        e=m["pages"].get(key,{})
        check(e.get("requested_url")==url,"URL binding: "+key)
        if e.get("path"):
            p=OUT/e["path"]; check(p.is_file() and sha(p.read_bytes())==e["sha256"] and p.stat().st_size==e["bytes"],"raw integrity: "+key)
        if key=="2020-21": continue
        if e.get("status")!=200:
            failures.append(key); continue
        check(urlparse(e.get("final_url","")).hostname in ("cornellbigred.com","www.cornellbigred.com"),"redirect domain: "+key)
        raw=(OUT/e["path"]).read_bytes()
        q=OUT/e["literal_path"]; parsed=read(q)
        check(sha(q.read_bytes())==e["literal_sha256"] and parse(raw)==parsed,"literal replay: "+key)
        if key in SEASONS:
            title=" ".join(x["literal_text"] for x in parsed["titles"])
            check(key in title and "Basketball" in title,"season identity: "+key)
            # Second raw-markup census, independent of the extraction parser.
            n=0
            for tag in re.findall(rb"<(?:li|tr|div|article)\b[^>]*>",raw,re.I):
                match=re.search(rb"\bclass\s*=\s*(['\"])(.*?)\1",tag,re.I|re.S)
                if match and b"sidearm-schedule-game" in match.group(2).split(): n+=1
            check(n==len(parsed["rows"])==e["row_count"] and n>0,"game-row coverage: "+key)
            counts[key]=n
        elif key=="dormancy-announcement":
            text=raw.decode("utf-8",errors="replace").lower()
            check("no competition for winter sports" in text and "2020" in text,"explicit dormancy evidence")
        elif key=="record-book":
            check("record book" in raw.decode("utf-8",errors="replace").lower(),"record-book identity")
    check(not failures,"retrieval failures: "+",".join(failures))
    check(set(counts)==set(SEASONS)-{"2020-21"},"active season coverage")
    # Dormancy is based on explicit announcement, not a failed request or redirect.
    check(m["pages"].get("dormancy-announcement",{}).get("status")==200,"dormancy source retrieved")
    result={"status":"PASS" if not errors else "BLOCKED","manifest_sha256":sha((OUT/"manifest.json").read_bytes()),"request_sha":m["request_sha"],"parent_checkpoint_commit":PARENT,"calendar_slots":128,"active_season_pages_verified":len(counts),"literal_row_count":sum(counts.values()),"season_row_counts":counts,"dormancy_evidence_url":DORMANCY,"dormancy_schedule_retrieval":m["pages"].get("2020-21"),"retrieval_failures":failures,"errors":errors,"parent_rows_preserved":141,"stage1_complete":False}
    dump(Path("cornell-source-verification.json"),result); print(json.dumps(result))
    if errors: sys.exit(1)

if __name__=="__main__":
    if sys.argv[1]=="collect": collect()
    elif sys.argv[1]=="verify": verify()
    else: raise SystemExit("invalid mode")
