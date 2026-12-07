from pathlib import Path
import base64, hashlib, json, zipfile, io
p=Path(__file__).resolve().parent
m=json.loads((p/'manifest-0061-parts.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
parts=[]
for x in m['parts']:
    b=base64.b64decode((p/x['filename']).read_text())
    assert len(b)==x['bytes'] and sha(b)==x['sha256']
    parts.append(b)
z=b''.join(parts)
assert len(z)==m['zip_bytes'] and sha(z)==m['zip_sha256']
with zipfile.ZipFile(io.BytesIO(z)) as f:
    assert f.testzip() is None
    inner=json.loads(f.read('manifest-0061.json'))
    assert set(f.namelist())==set(inner['members'])|{'manifest-0061.json'}
    for n,x in inner['members'].items():
        b=f.read(n)
        assert len(b)==x['bytes'] and sha(b)==x['sha256']
    assert sha(f.read('working-stage3a1-ledger.csv'))=='6bdebc4381b4926cd17ba5e6cf93e4e62f9245e67b670e6fe10dcada861e3e6b'
(p/m['zip_filename']).write_bytes(z)
print(m['zip_sha256'])
