#!/bin/sh
python3 gen.py && python3 - <<'PY'
import os,json
os.chdir('site')
files=[]
for r,d,f in os.walk('.'):
    for x in f:
        if x!='sw.js': files.append('./'+os.path.relpath(os.path.join(r,x)))
open('sw.js','w').write("const C='tools-v1';const A=%s;\nself.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(A)));self.skipWaiting()});\nself.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x))))));\nself.addEventListener('fetch',e=>{e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)))});\n"%json.dumps(files))
PY
