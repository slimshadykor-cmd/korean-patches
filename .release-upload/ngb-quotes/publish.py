import hashlib, io, json, lzma, struct, zipfile, zlib
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
old=['9e10de2ec002867771abac9d839ceac8380942441b97afb61b73f289d4dfc8a2','44f71a921e7280e613e7e8b7a7bebba8e82343d4803de188ca9f446b59aafba8']
new=['94ce88940b5044f67d4805ffdb21ff553c415aa2a5b0fd0af8fe1c48a3a335b8','e411cedb2cab5d5d141ee2102cfb623a812de7d4b5a92dbe767faf7bb4e47848']
sizes=[63832650,72035384]
names=['NGB_Korean_Patch_v2.0.zip','NGB_Korean_Patch_v2.1.zip']
sums=['SHA256SUMS.txt','SHA256SUMS-v2.1.txt']
def verify(b,i):
 assert len(b)==sizes[i] and sha(b)==new[i],(len(b),sha(b))
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  root=names[i][:-4]+'/'
  assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
  hashes=json.loads(z.read(root+'FILE_HASHES.json'))
  for n,h in hashes.items():
   data=z.read(root+n)
   assert sha(data)==(h if isinstance(h,str) else h['sha256']),n
  print(names[i],len(b),sha(b),len(z.namelist()),len(hashes),'OK',flush=True)
def rebuild(b,i,spec):
 assert sha(b)==old[i]
 data,tail=spec
 with zipfile.ZipFile(io.BytesIO(b)) as z:
  out=bytearray()
  assert len(z.infolist())==len(data)
  for info,(hdr,d) in zip(z.infolist(),data):
   h=bytes.fromhex(hdr)
   out.extend(h)
   y=z.read(info)
   if d and d[0]=='j':
    o=json.loads(y)
    for path,val in d[1]:
     p=o
     for k in path[:-1]:p=p[k]
     if path[-1] is None:p.extend(val)
     else:p[path[-1]]=val
    y=json.dumps(o,ensure_ascii=False,indent=2).replace('\n','\r\n').encode()
   elif d:
    y=bytearray(y)
    for off,v in d[1]:
     r=bytes.fromhex(v);y[off:off+len(r)]=r
   assert zlib.crc32(y)==struct.unpack_from('<I',h,14)[0],info.filename
   if h[8]==8:y=zlib.compress(y,5,-15)
   assert len(y)==struct.unpack_from('<I',h,18)[0],info.filename
   out.extend(y)
  out.extend(bytes.fromhex(tail))
 verify(out,i)
 return out

import os, subprocess, urllib.request, time
repo='slimshadykor-cmd/korean-patches'
assert os.environ['GITHUB_REPOSITORY']==repo
ep='repos/'+repo+'/releases'
url=ep+'/423298286'
def gh(*args,body=None):
 return subprocess.check_output(['gh','api',*args]+(['--input','-'] if body is not None else []),input=json.dumps(body).encode() if body is not None else None)
def get():return json.loads(gh(url))
def assets():return {x['name']:x for x in get()['assets']}
def rename(id,name):gh(ep+'/assets/'+str(id),'-X','PATCH',body={'name':name})
def remove(id):gh(ep+'/assets/'+str(id),'-X','DELETE')
def read(a):return gh(ep+'/assets/'+str(a['id']),'-H','Accept: application/octet-stream')
r=get()
assert r['tag_name']=='ngb-v2.0' and not r['draft'] and not r.get('immutable')
before=assets()
assert set(before)==set(names+sums)
assert r['body'].replace('\r','').strip()==Path('original.md').read_text().strip()
files={}
for i,s in enumerate(json.loads(lzma.decompress(Path('changes.xz').read_bytes()))):
 n=names[i]
 assert before[n]['digest']=='sha256:'+old[i]
 files[n]=rebuild(read(before[n]),i,s)
 files[sums[i]]=(new[i]+'  '+n+'\n').encode()
 assert old[i] in read(before[sums[i]]).decode('utf-8-sig')
body=Path('updated.md').read_text()
for h in new:assert h in body
suffix=str(os.environ['GITHUB_RUN_ID'])
staged={};backup={};done=[];edited=False
try:
 for n,b in files.items():
  tmp=n+'.stage-'+suffix
  Path(tmp).write_bytes(b)
  subprocess.run(['gh','release','upload','ngb-v2.0',tmp,'--repo',repo],check=True)
  a=assets()[tmp];staged[n]=a['id']
  assert a['digest']=='sha256:'+sha(b) and a['size']==len(b)
 current=assets()
 assert all(current[n]['id']==before[n]['id'] for n in files) and get()['body']==r['body']
 for n in files:
  rename(before[n]['id'],n+'.backup-'+suffix);backup[n]=before[n]['id']
  rename(staged[n],n);done.append(n)
 current=assets()
 for n,b in files.items():
  assert current[n]['id']==staged[n] and current[n]['digest']=='sha256:'+sha(b)
  assert current[n]['browser_download_url']==before[n]['browser_download_url']
  with urllib.request.urlopen(current[n]['browser_download_url']+'?check='+suffix,timeout=150) as f:dl=f.read()
  assert dl==b
  if n in names:verify(dl,names.index(n))
 assert get()['body']==r['body']
 edited=True
 gh(url,'-X','PATCH',body={'body':body})
 assert get()['body'].replace('\r','').strip()==body.strip()
except Exception:
 if edited:gh(url,'-X','PATCH',body={'body':r['body']})
 for n in reversed(done):rename(staged[n],n+'.stage-'+suffix)
 for n,id in backup.items():rename(id,n)
 for id in staged.values():remove(id)
 raise
for id in backup.values():remove(id)
assert set(assets())==set(files)
print('Published and verified both patches.')
