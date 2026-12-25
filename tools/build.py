import os,hashlib,json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); keep=[]
for d,_,f in os.walk('.'):
    for x in f:
        p=os.path.join(d,x)[2:]
        if p.split('/')[0] in('img','fonts','icons') or p in('index.html','app.css','app.js','data.js','manifest.webmanifest'): keep.append(p)
json.dump({'name':'香籤','short_name':'香籤','lang':'zh-Hant-TW','start_url':'./','scope':'./','display':'standalone','orientation':'portrait','background_color':'#F7F2E6','theme_color':'#F7F2E6','icons':[{'src':'icons/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'icons/icon-512.png','sizes':'512x512','type':'image/png'}]},open('manifest.webmanifest','w'),ensure_ascii=False,indent=1)
if 'manifest.webmanifest' not in keep: keep.append('manifest.webmanifest')
keep.sort(); h=hashlib.sha256()
for p in keep: h.update(p.encode()); h.update(open(p,'rb').read())
v=h.hexdigest()[:10]
open('sw.js','w').write(f"""const V='xq-{v}',F={json.dumps(['./']+keep)};
self.addEventListener('install',e=>e.waitUntil((async()=>{{const c=await caches.open(V);for(let i=0;i<F.length;i+=8)await Promise.all(F.slice(i,i+8).map(async u=>{{const r=await fetch(new Request(u,{{cache:'reload'}}));if(!r.ok)throw new Error(u);await c.put(u,r)}}))}})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{{for(const k of await caches.keys())if(k.startsWith('xq-')&&k!==V)await caches.delete(k);await self.clients.claim()}})()));
self.addEventListener('message',e=>{{if(e.data==='go')self.skipWaiting()}});
self.addEventListener('fetch',e=>{{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith(new URL('move/',self.registration.scope).pathname))return;e.respondWith((async()=>{{const c=await caches.open(V),m=await c.match(e.request.mode==='navigate'?'./':e.request,{{ignoreSearch:true}});return m||fetch(e.request)}})())}});
""")
print(v,len(keep),'files',sum(os.path.getsize(p) for p in keep)//1024,'KB')
