import re,json,os,shutil
h=open('orig.html').read()
def r(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
h,n=re.subn(r'<meta name="claude:search"[^>]*>\n','<meta name="description" content="Koch-App für die Familie: Was gibt es heute? Wochenplan, Rezepte passend zum Vorrat, Kochen Schritt für Schritt und eine Einkaufsliste, die sich selber schreibt.">\n<meta name="theme-color" content="#1f5fa8"><meta property="og:title" content="Familienküche"><meta property="og:description" content="Was gibt es heute? Wochenplan, Rezepte und Einkaufsliste für die Familie."><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png">\n',h);assert n==1
h,n=re.subn(r'<link rel="stylesheet" href="https://fonts.googleapis[^>]*>\n<style>\n','<style>\n'+''.join(f'@font-face{{font-family:Gabarito;font-weight:{w};font-display:swap;src:url(fonts/gabarito-latin-{w}-normal.woff2) format("woff2")}}\n' for w in(400,600,800)),h);assert n==1
# Fotos und KI gibt es nur in der Claude-Version
r("zeile('foto','Foto machen'","S&&zeile('foto','Foto machen'");r("zeile('bild','Fotos aus der Galerie'","S&&zeile('bild','Fotos aus der Galerie'");r("zeile('zettel','Kassenzettel fotografieren'","S&&zeile('zettel','Kassenzettel fotografieren'")
r("'Noch leer. Am schnellsten geht es mit einem Foto.'","'Noch leer. Tippe oben auf «Etwas hinzufügen».'")
r("Erfasst, was im Kühlschrank ist. Am schnellsten mit Foto.","Erfasst, was im Kühlschrank ist: antippen, eintippen oder diktieren.")
r("Suchen, filtern oder Claude nach neuen Ideen fragen.","Suchen und filtern. Was zu eurem Vorrat passt, steht zuoberst.")
r("Es kann nichts kaputt gehen.'","Eure Angaben bleiben nur auf diesem Gerät und werden nirgends hochgeladen.'")
r("knopf('Rezept von Cookidoo',ckBlatt,{},li('such'))","extern('Rezepte auf Cookidoo suchen','https://cookidoo.ch/search/de-CH')")
h,n=re.subn(r",heute\(\)<='2027-01-01'\?E\('p',\{className:'karte gelb',text:'Feiertage[^}]*\}\):null","",h);assert n==1
# Aktionen: nur was noch gilt, danach Links
i=h.index('const SNAP=')+11;j=h.index("],SNAPT=")+1
s=[o for o in json.loads(h[i:j]) if (o[6] or '9')>'2026-12-31'];h=h[:i]+json.dumps(s,ensure_ascii=False,separators=(',',':'))+h[j:]
r("'Die gespeicherten Aktionen sind abgelaufen.'+(C?' Tippe oben auf «Neuste Aktionen holen».':'')","'Hier sind gerade keine aktuellen Aktionen gespeichert. Die neusten findest du unter den Quellen weiter unten.'")
# Liste ans andere Handy schicken
r("knopf('Liste kopieren',()=>kopie(l)),","navigator.share&&knopf('Liste senden',()=>navigator.share({title:'Einkaufsliste',text:ltext(l)}).catch(()=>{}),{className:'pri'}),knopf('Liste kopieren',()=>kopie(l)),")
r("E('h2',{text:'In die Bring-App'}),E('p',{text:'Liste kopieren, Bring öffnen und dort einfügen.'})","E('h2',{text:'Liste weitergeben'}),E('p',{text:'An ein anderes Handy senden, oder kopieren und in Bring einfügen.'})")
r("async function kopie(l){const t=[","const ltext=l=>[")
r("...L.filter(p=>!H[p.t]).map(p=>p.t)].join('\\n');try{await","...L.filter(p=>!H[p.t]).map(p=>p.t)].join('\\n');\nasync function kopie(l){const t=ltext(l);try{await")
r("}</script></body></html>","if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});navigator.storage?.persist?.().catch(()=>{});\n}</script></body></html>")
os.makedirs('site/fonts',exist_ok=True);open('site/index.html','w').write(h)
for w in(400,600,800):shutil.copy(f'f/package/files/gabarito-latin-{w}-normal.woff2','site/fonts/')
shutil.copy('f/package/LICENSE','site/fonts/LIZENZ.txt')
open('site/.nojekyll','w').close()
json.dump({"name":"Familienküche","short_name":"Küche","lang":"de-CH","start_url":"./","scope":"./","display":"standalone","background_color":"#ffffff","theme_color":"#1f5fa8","icons":[{"src":f"icon-{q}.png","sizes":f"{q}x{q}","type":"image/png","purpose":p} for q in(192,512) for p in("any","maskable")]},open('site/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open('site/sw.js','w').write('''// Zuerst das Netz, damit Neues sofort da ist. Ohne Netz kommt die gespeicherte Fassung.
const K='kueche-1',D=['./','manifest.webmanifest','icon-192.png','icon-512.png',...[400,600,800].map(w=>`fonts/gabarito-latin-${w}-normal.woff2`)];
addEventListener('install',e=>e.waitUntil(caches.open(K).then(c=>c.addAll(D)).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(l=>Promise.all(l.filter(k=>k.startsWith('kueche-')&&k!==K).map(k=>caches.delete(k)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{if(r.ok){const k=r.clone();caches.open(K).then(c=>c.put(e.request,k))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||(e.request.mode==='navigate'?caches.match('./'):Response.error()))))});
''')
