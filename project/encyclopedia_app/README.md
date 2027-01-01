# প্রবাসীর আইনকোষ (অ্যাপ)

- `python3 -I build.py` চালালে সব অনুবাদ পড়ে `data.json`, অফলাইন `index.html` আর প্রকাশের `web/` ফোল্ডার নতুন করে তৈরি হয় (২-৩ মিনিট লাগে)।
- `index.html`: সব এক ফাইলে (নকশা, ফন্ট, ডেটা), নেট ছাড়া চলে।
- `web/`: আর্টিফ্যাক্টের জন্য। `web/index.html` হালকা, ধারার পুরো লেখা `web/data/<n>.txt` থেকে দরকারমতো আসে।
- পড়ে: `sources/`, `../translations/**`, `../encyclopedia/laws/*.json`, `../encyclopedia/source_it/`, পরিভাষা তালিকা।
- আইনের নাম, ইতিহাস ও সাধারণ করণীয়: `laws_meta.json`। নকশা ও হোমের বিষয়-তালিকা (`TOPICS`): `template.html`। ফন্ট: `fonts/`।
- প্রকাশ: `web/index.html` আর `web/data/`-এর সব ফাইল একসাথে, একই পথে (`index.html`, `data/0.txt` ...) আর্টিফ্যাক্টে দিন (slug 92499882-c1bd-4125-8573-efa4c3b06a50)। শুধু `index.html` দিলে ধারাগুলো ভুল টুকরো থেকে খুলতে পারে। অ্যাপটা sample (ছবিসহ), downloads ও tts সুবিধা ব্যবহার করে।

- শুধু নকশা বদলালে: `python3 -I build.py --pack` (আগের `data.json` থেকে, কয়েক সেকেন্ড)।
- GitHub সংস্করণ: build চালালে `github/` তৈরি হয় (`github_static/`-এর sw.js, manifest, আইকনসহ)। এর সব ফাইল রিপো `mony3d/ainkosh`-এর `main`-এর গোড়ায় দিলে https://mony3d.github.io/ainkosh/ হালনাগাদ হয়। ইমেইল বা ব্যক্তিগত তথ্য রিপোতে দেবেন না।
- সার্চের সাজেশন: `template.html`-এর `suggest()`; সমার্থক শব্দ `SYN`-এ।

`topic_guides.py`: যে ধারায় "মামলা এলে", "মামলা করতে" বা "প্রমাণ" অংশ খুব ছোট, সেখানে `build.py`-এর `polish()` বিষয় অনুযায়ী সাধারণ পথ বসায়। ২০২৭-এর নতুন ও হালনাগাদ ধারা: `translations/_baki_2027/`।

ধারার অংশ (`part`): `code` মূল আইন, `decree` অনুমোদন ডিক্রি, `pre` দেওয়ানি বিধির শুরুর বিধান, `all2`/`all3`/`all4` পরিশিষ্ট, `tab` ছক। JSONL-এর `eId` থেকে ঠিক হয় (`preleggi_art_16`, `all2_art_13-bis`, `tab_art_A`)। নতুন অংশ আনলে `build.py`-এর `PARTS` আর `template.html`-এর `PARTS`/`PL` একসাথে বদলান। পরিশিষ্ট লেখা হয় `translations/_baki_2027/_batches/annex*.txt`, `preleggi_*.txt`-এ, জোড়া দেয় `tools/annex.py`।
