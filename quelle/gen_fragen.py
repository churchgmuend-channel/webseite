"""Erzeugt fragen/index.html aus fragen.py. Wird von gen.py mit aufgerufen."""
import os,html
from urllib.parse import quote
from fragen import FRAGEN,THEMEN
AUS=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'fragen')
SEITE='../'
DM='https://ig.me/m/goodnewsfridays'
e=lambda s:html.escape(s,quote=False)
pfeil='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M4 12h16M13 5l7 7-7 7"/></svg>'
play='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.2v13.6a.6.6 0 0 0 .92.5l10.4-6.8a.6.6 0 0 0 0-1L8.92 4.7A.6.6 0 0 0 8 5.2z"/></svg>'
icI='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor"/></svg>'
icM='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="3"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>'
MAIL='mailto:church.gmuend@gmail.com?subject='+quote('Meine Frage')+'&amp;body='+quote('Hey, ich habe eine Frage: ')
zitat=lambda v:'„'+e(v)+'“'

liste=''.join(f'<section class="thema" data-n="{i}"><h2>{e(t)}</h2><ul>'+''.join(f'<li><a href="#{q["id"]}"><span>{e(q["f"])}</span>{pfeil}</a></li>' for q in qs)+'</ul></section>' for i,(t,qs) in enumerate(THEMEN))
wahl='<button aria-pressed="true" data-n="">Alle</button>'+''.join(f'<button aria-pressed="false" data-n="{i}">{e(t)}</button>' for i,(t,_) in enumerate(THEMEN))

def artikel(i,q):
    n=FRAGEN[(i+1)%len(FRAGEN)]
    hilfe='<p class="hilfe">Du weißt gerade nicht mehr weiter? Bei der TelefonSeelsorge hört dir jederzeit jemand zu, kostenlos und anonym: <a href="tel:08001110111">0800 111 0 111</a></p>' if q.get('hilfe') else ''
    message=''
    if q['m']:
        yid,titel,reihe,dauer,bild=q['m']
        message=f'''<a class="message" href="{SEITE}#message-{yid}"><span class="bild"><img src="../img/{bild}.jpg" alt="Titelbild der Reihe {e(reihe)}" loading="lazy"><i>{play}</i></span>
<span class="info"><span>Die Message dazu</span><strong>{e(titel)}</strong><em>{e(q['w'])}</em><span>{e(reihe)}, {dauer} Minuten</span></span></a>'''
    return f'''<article id="{q['id']}" data-titel="{html.escape(q['f'])}">
<div class="oben"><h1 tabindex="-1">{e(q['f'])}</h1></div>
<div class="mitte"><div class="antwort"><p class="kurz">{e(q['k'])}</p>{''.join(f'<p>{e(p)}</p>' for p in q['t'])}{hilfe}</div>
<div class="karten"><blockquote><p>{zitat(q['v'])}</p><cite>{e(q['s'])}</cite></blockquote>
<div class="heute"><h2>Für heute</h2><p>{e(q['h'])}</p></div></div></div>
{message}
<section class="einladung"><div><h2>Lieber persönlich darüber reden?</h2><p>Jeden Freitag um 19:30 Uhr essen wir zusammen, hören eine Message und reden über die Frage des Abends.</p><a class="btn" href="{SEITE}#freitag">So kannst du dabei sein</a></div><img src="../img/tisch.jpg" alt="Gemeinsames Essen am Freitagabend" loading="lazy"></section>
<a class="naechste" href="#{n['id']}"><span>Nächste Frage</span><strong>{e(n['f'])}</strong>{pfeil}</a>
</article>'''
artikel_html=''.join(artikel(i,q) for i,q in enumerate(FRAGEN))

seite=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<title>Fragen an Gott | CHURCH. Schwäbisch Gmünd</title>
<link rel="canonical" href="https://church-gmuend.de/fragen/">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Darf ich zweifeln? Ist Gott da, wenn ich mich allein fühle? Kurze Antworten in einfacher Sprache, von CHURCH. in Schwäbisch Gmünd.">
<style>
@font-face{{font-family:"Inter Tight";src:url(../fonts/inter-tight.woff2) format("woff2");font-weight:100 900;font-display:swap}}
:root{{color-scheme:light;--ink:#0a0a0b;--paper:#f4f0e9;--blue:#1a12d6;--orange:#ff6a1f;--sun:#ffb31f;--pad:clamp(16px,3.2vw,56px);--ease:cubic-bezier(.2,.8,.15,1)}}
*{{box-sizing:border-box;min-width:0}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--paper);color:var(--ink);font:500 clamp(18px,1.35vw,22px)/1.5 "Inter Tight",Inter,"Helvetica Neue",Arial,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}}
h1,h2,p,ul,blockquote{{margin:0;padding:0}}ul{{list-style:none}}a{{color:inherit;text-decoration:none}}img{{display:block;width:100%;height:100%;object-fit:cover}}
h1,strong{{font-weight:650;letter-spacing:-.042em;text-wrap:balance}}
:focus-visible{{outline:3px solid var(--sun);outline-offset:4px;border-radius:6px}}h1:focus{{outline:0}}
[hidden]{{display:none!important}}
@media(prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}

header{{position:absolute;inset:0 0 auto;z-index:5;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:calc(14px + env(safe-area-inset-top,0px)) var(--pad) 14px;color:#fff}}
header .logo{{font-size:30px;font-weight:650;letter-spacing:-.055em;line-height:44px}}
header nav{{display:flex;gap:30px;font-weight:600;font-size:18px}}header nav a{{line-height:44px}}header nav a:hover{{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:2px}}
@media(max-width:820px){{header .weit{{display:none}}}}

#start{{position:relative;min-height:min(72svh,820px);display:flex;flex-direction:column;justify-content:flex-end;padding:120px var(--pad) clamp(28px,4vw,60px);background:#6f5fa8 url(../img/blume.jpg) center/cover;color:#fff;isolation:isolate}}
#start::after{{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(rgba(10,6,40,.28),rgba(10,6,40,.06) 35%,rgba(10,6,40,.5))}}
#start h1{{font-size:clamp(58px,13.6vw,226px);line-height:.88;text-transform:uppercase}}
#start p{{font-size:clamp(20px,1.9vw,32px);font-weight:600;line-height:1.28;letter-spacing:-.012em;max-width:26em;margin-top:clamp(18px,2vw,32px)}}

#liste{{padding:clamp(20px,3vw,48px) var(--pad) clamp(70px,9vw,150px)}}
.wahl{{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;margin:0 calc(var(--pad)*-1);padding:4px var(--pad)}}.wahl::-webkit-scrollbar{{display:none}}
.wahl button{{flex:none;font:inherit;font-size:18px;font-weight:600;letter-spacing:-.01em;color:inherit;background:none;border:0;box-shadow:inset 0 0 0 2px currentColor;border-radius:99px;min-height:48px;padding:0 22px;cursor:pointer;transition:background .25s,color .25s}}.wahl button[aria-pressed=true]{{background:var(--ink);color:var(--paper)}}@media(hover:hover){{.wahl button[aria-pressed=false]:hover{{background:var(--orange)}}}}
.thema{{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:0 clamp(20px,3vw,56px);padding-top:clamp(40px,4.6vw,84px)}}.thema h2{{font-size:clamp(20px,1.7vw,28px);font-weight:650;letter-spacing:-.03em;line-height:1.15;padding-top:clamp(18px,2vw,34px);color:var(--blue)}}.thema ul{{border-top:2px solid}}
@media(max-width:820px){{.thema{{grid-template-columns:minmax(0,1fr)}}.thema h2{{padding:0 0 12px;font-size:22px}}}}
#liste li{{border-bottom:2px solid}}
#liste a{{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:clamp(16px,1.5vw,26px) 0;font-size:clamp(25px,3.1vw,52px);font-weight:600;line-height:1.04;letter-spacing:-.042em;position:relative;isolation:isolate;transition:padding .6s var(--ease),color .3s}}
#liste a span{{text-wrap:balance}}
#liste a::before{{content:"";position:absolute;inset:0 -14px;background:var(--blue);z-index:-1;transform:scaleY(0);transform-origin:50% 100%;transition:transform .5s var(--ease)}}
#liste svg{{width:clamp(24px,3vw,52px);flex:none}}
#liste a:active{{color:#fff}}#liste a:active::before{{transform:none}}
@media(hover:hover){{#liste a:hover{{color:#fff;padding-left:clamp(0px,1.4vw,24px)}}#liste a:hover::before{{transform:none}}}}

#eigene{{background:var(--orange);padding:clamp(70px,9vw,150px) var(--pad)}}
#eigene h2{{font-size:clamp(46px,9.6vw,160px);font-weight:650;letter-spacing:-.042em;line-height:.9;text-transform:uppercase;text-wrap:balance}}
#eigene>p{{font-size:clamp(20px,1.9vw,32px);line-height:1.3;max-width:27em;margin:clamp(22px,2.4vw,40px) 0 clamp(26px,3vw,46px)}}
.wege{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px;max-width:900px}}
.wege a{{display:flex;align-items:center;gap:16px;min-height:84px;padding:14px 26px;border-radius:26px;background:var(--ink);color:var(--paper);font-weight:650;font-size:clamp(20px,1.8vw,27px);letter-spacing:-.02em;line-height:1.15;transition:background .3s}}.wege svg{{width:28px;flex:none}}.wege a:hover,.wege a:active{{background:var(--blue);color:#fff}}
#eigene .adr{{font-size:18px;margin:14px 0 0;font-weight:600}}

article .oben{{background:var(--blue);color:#fff;padding:calc(clamp(116px,12vw,190px) + env(safe-area-inset-top,0px)) var(--pad) clamp(34px,4vw,70px)}}
article h1{{font-size:clamp(42px,7.6vw,124px);line-height:.94;max-width:11em;text-wrap:balance}}
.mitte{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(34px,5vw,96px);padding:clamp(38px,5vw,90px) var(--pad) clamp(60px,7vw,120px);align-items:start}}
.antwort p{{max-width:34em;text-wrap:pretty}}.antwort p+p{{margin-top:1em}}
.antwort .kurz{{font-size:clamp(27px,3vw,50px);font-weight:650;line-height:1.1;letter-spacing:-.034em;max-width:20em;text-wrap:balance}}.antwort .kurz+p{{margin-top:1.4em}}
.antwort .hilfe{{border-top:2px solid;padding-top:18px;margin-top:30px;font-size:17px}}.hilfe a{{font-weight:650;text-decoration:underline;text-underline-offset:4px;white-space:nowrap}}
.karten{{display:grid;gap:14px}}
.karten>*{{border-radius:clamp(18px,2vw,34px);padding:clamp(22px,2.3vw,40px)}}
blockquote{{background:url(../img/form.jpg) center/cover;color:var(--ink);position:relative;isolation:isolate;overflow:hidden}}blockquote::before{{content:"";position:absolute;inset:0;z-index:-1;background:rgba(255,196,150,.62)}}
blockquote p{{font-size:clamp(22px,1.95vw,33px);font-weight:600;line-height:1.24;letter-spacing:-.022em;text-wrap:pretty}}cite{{display:block;font-style:normal;font-weight:650;margin-top:18px}}
.heute{{background:var(--ink);color:var(--paper)}}.heute h2{{font-size:clamp(22px,1.9vw,30px);font-weight:650;letter-spacing:-.03em;line-height:1.1;margin-bottom:10px;color:var(--sun)}}
.message{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(22px,5vw,96px);align-items:center;background:var(--ink);color:var(--paper);padding:clamp(40px,5vw,90px) var(--pad)}}
.message .bild{{position:relative;display:block;aspect-ratio:596/336;border-radius:clamp(12px,1.4vw,24px);overflow:hidden}}.message img{{transition:transform 1.2s var(--ease)}}
.message i{{position:absolute;left:clamp(14px,1.8vw,30px);bottom:clamp(14px,1.8vw,30px);width:clamp(64px,6.6vw,110px);aspect-ratio:1;border-radius:50%;background:var(--orange);color:var(--ink);display:grid;place-items:center;transition:background .3s}}.message i svg{{width:44%}}
.message .info{{display:grid;gap:12px;font-weight:600}}.message strong{{font-size:clamp(36px,4.7vw,80px);line-height:.96}}.message .info span{{opacity:.75}}.message em{{font-style:normal;font-weight:500;font-size:clamp(18px,1.5vw,24px);line-height:1.4;max-width:30em;margin:6px 0 10px}}
@media(hover:hover){{.message:hover img{{transform:scale(1.04)}}.message:hover i{{background:var(--sun)}}}}
.einladung{{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(24px,5vw,96px);align-items:center;padding:clamp(48px,6vw,110px) var(--pad)}}.einladung h2{{font-size:clamp(32px,4.2vw,72px);font-weight:650;letter-spacing:-.042em;line-height:.98;text-wrap:balance}}.einladung p{{max-width:30em;margin:16px 0 26px}}.einladung img{{aspect-ratio:16/10;border-radius:clamp(12px,1.4vw,24px)}}
.btn{{display:inline-flex;align-items:center;min-height:56px;padding:0 1.5em;border-radius:99px;background:var(--ink);color:var(--paper);font-weight:600;transition:background .3s}}.btn:hover,.btn:active{{background:var(--blue);color:#fff}}
.naechste{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 24px;align-items:center;background:var(--orange);padding:clamp(34px,4.4vw,76px) var(--pad);transition:background .3s}}.naechste span{{grid-column:1/-1;font-weight:600}}.naechste strong{{font-size:clamp(32px,5.6vw,94px);line-height:.98}}.naechste svg{{width:clamp(30px,4vw,64px);transition:transform .5s var(--ease)}}
@media(hover:hover){{.naechste:hover{{background:var(--sun)}}.naechste:hover svg{{transform:translateX(8px)}}}}
@media(max-width:820px){{.mitte,.message,.einladung{{grid-template-columns:minmax(0,1fr)}}}}

footer{{background:var(--ink);color:var(--paper);padding:clamp(34px,4vw,60px) var(--pad) calc(26px + env(safe-area-inset-bottom,0px));display:grid;gap:14px;font-size:16px;line-height:1.45}}
footer p{{max-width:62em}}footer a{{text-decoration:underline;text-underline-offset:4px}}footer .rechte{{opacity:.7}}
</style></head><body>
<header><a class="logo" href="{SEITE}" aria-label="CHURCH. Webseite">CHURCH.</a><nav aria-label="Menü"><a class="weit" href="{SEITE}#treffen">Treffen</a><a class="weit" href="{SEITE}#messages">Messages</a><a class="weit" href="{SEITE}#kontakt">Kontakt</a><a id="alle" href="#fragen" hidden>Alle Fragen</a></nav></header>
<main>
<div id="uebersicht">
<section id="start"><h1>Was fragst du dich?</h1><p>{len(FRAGEN)} ehrliche Fragen über Gott und das Leben, mit kurzen Antworten in einfachen Worten.</p></section>
<section id="liste"><div class="wahl" role="group" aria-label="Thema wählen">{wahl}</div>{liste}</section>
<section id="eigene"><h2>Deine Frage fehlt?</h2><p>Schreib sie uns. Du kannst auch am Freitag um 19:30 Uhr vorbeikommen und sie direkt stellen.</p>
<div class="wege"><a href="{DM}">{icI}<span>Auf Instagram fragen</span></a><a href="{MAIL}">{icM}<span>Per E-Mail fragen</span></a></div><p class="adr">church.gmuend@gmail.com</p></section>
</div>
<div id="antworten">{artikel_html}</div>
</main>
<footer><p>Brauchst du sofort jemanden zum Reden? Die TelefonSeelsorge ist rund um die Uhr da, kostenlos und anonym: <a href="tel:08001110111">0800 111 0 111</a>. Bei Gefahr ruf die 112.</p>
<p class="rechte">Bibelverse: Hoffnung für alle™, Copyright © 1983, 1996, 2002, 2015 by Biblica, Inc. Alle Rechte vorbehalten.</p><p>© CHURCH. Schwäbisch Gmünd</p></footer>
<script>{{
const liste=document.getElementById('uebersicht'),alle=document.getElementById('alle'),artikel=[...document.querySelectorAll('article')],titel=document.title;
let erst=true,zurueck=0;
const zeige=()=>{{
  const id=decodeURIComponent(location.hash.slice(1)),a=artikel.find(x=>x.id===id);
  if(a&&!liste.hidden&&!erst)zurueck=scrollY;
  liste.hidden=!!a;alle.hidden=!a;artikel.forEach(x=>x.hidden=x!==a);
  document.title=a?a.dataset.titel:titel;
  scrollTo({{top:a||erst?0:zurueck,behavior:'instant'}});
  if(a&&!erst)a.querySelector('h1').focus({{preventScroll:true}});
  erst=false}};
if('scrollRestoration' in history)history.scrollRestoration='manual';
addEventListener('click',e=>{{if(e.target.closest('a')&&!liste.hidden)zurueck=scrollY}},true);
addEventListener('hashchange',zeige);zeige();
const knoepfe=[...document.querySelectorAll('.wahl button')],themen=[...document.querySelectorAll('.thema')];
knoepfe.forEach(b=>b.onclick=()=>{{knoepfe.forEach(k=>k.setAttribute('aria-pressed',k===b));themen.forEach(t=>t.hidden=b.dataset.n!==''&&t.dataset.n!==b.dataset.n);b.scrollIntoView({{inline:'center',block:'nearest',behavior:'smooth'}})}});
}}</script>
</body></html>'''
os.makedirs(AUS,exist_ok=True);open(os.path.join(AUS,'index.html'),'w').write(seite)
print(len(FRAGEN),'Fragen,',len(seite),'Zeichen')
