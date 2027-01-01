/* পাতার খোলস অফলাইনে রাখে। ধারার data/ অংশ পাতা নিজেই 'ak-data' ক্যাশে রাখে। */
const C='ak-shell',FILES=['./','manifest.webmanifest','icons/192.png','icons/512.png','icons/180.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET'||u.origin!==location.origin||u.pathname.includes('/data/'))return;
  const key=e.request.mode==='navigate'?'./':e.request;
  const net=fetch(e.request).then(async r=>{if(r.ok)await (await caches.open(C)).put(key,r.clone());return r});
  e.waitUntil(net.catch(()=>{}));
  /* নেট ধীর হলে ৪ সেকেন্ড পর জমা কপি দেখায়, নতুনটা পেছনে নামে */
  e.respondWith((async()=>{
    const old=await (await caches.open(C)).match(key);
    if(!old)return net;
    return Promise.race([net.catch(()=>old),new Promise(f=>setTimeout(()=>f(old),4000))]);
  })());
});
