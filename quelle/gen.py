P=lambda n,a,c='':f'<div class="ph {c}"><img src="img/{n}.jpg" alt="{a}" loading="lazy"></div>'
E5=''.join(f'<i aria-hidden="true" style="--k:{k};--o:{o}">CHURCH.</i>' for k,o in[(-2,.22),(2,.22),(-1,.45),(1,.45)])
echo=f'<span class="echo">{E5}<b>CHURCH.</b></span>'
up='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 19 19 5M7 5h12v12"/></svg>'
YT='https://www.youtube.com/@ChurchSchw%C3%A4bischGm%C3%BCnd';IG='https://www.instagram.com/goodnewsfridays';WA='https://whatsapp.com/channel/0029VbA0N7vD8SDv2tYsJi27'
import sys;import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from predigten import REIHEN
import json,gen_fragen
from fragen import F,WOCHEN
from urllib.parse import quote
DM='https://ig.me/m/goodnewsfridays'
icI='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor"/></svg>'
icM='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="3"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>'
def two(was):
    mail='mailto:church.gmuend@gmail.com?subject='+quote('Treffpunkt '+(was[0] or 'erfragen'))+'&amp;body='+quote(f'Hey, ich würde gerne {was[1]}kommen. Könnt ihr mir den Treffpunkt schicken?')
    return f'<div class="two"><a href="{DM}">{icI}<span>Auf Instagram anschreiben</span></a><a href="{mail}">{icM}<span>Per E-Mail anschreiben</span></a></div><p class="adr"><span>church.gmuend@gmail.com</span><button class="cp">Kopieren</button></p>'
def ask(*was): return f'<details class="ask"><summary><span class="zu">Treffpunkt erfragen</span><span class="auf">Wie willst du schreiben?</span><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M10 3v14M3 10h14"/></svg></summary><div>{two(was)}</div></details>'
def lines(*l,off=0): return ''.join(f'<span class="ln" style="--i:{i+off}"><span>{x}</span></span>' for i,x in enumerate(l))
strip=[('gitarre','Zwei Frauen mit Gitarre vor bunter Deko'),('tisch','Gemeinsames Pizzaessen am langen Tisch'),('bart1','Vier Frauen mit aufgeklebten Schnurrbärten'),('hoodie','Zwei Männer Arm in Arm, einer im CHURCH. Hoodie'),('pizza','Flammkuchen auf einem Teller'),('vier','Vier Frauen mit Fächer und Gitarre'),('schuhe','Viele Paar Schuhe im Flur'),('umarmung','Zwei Frauen umarmen sich'),('bart3','Gruppe an einem Themenabend'),('lachen','Lachende Frau am gedeckten Tisch')]
grid=[('faecher','Zwei Männer mit Fächer und Gitarre'),('runde','Drei Männer am Tisch'),('drei','Drei Frauen lächeln in die Kamera'),('kuchen','Geburtstagskuchen mit Kerzen'),('bart5','Zwei Frauen mit Schnurrbart und roter Mütze')]
R=[('Jan','Stärker als gestern','Lebe für das, was zählt'),('Feb','Der Tisch','Wer sitzt mit dir, wenn das Leben ernst wird'),('März','Ketten, die du liebst','Loslassen, was uns zerstört'),('April','Lazarus Moment','Wenn Jesus deinen Namen ruft'),('Mai','Dritte Person','Die Kraft, die alles ändert'),('Juni','Golden','Die beste Zeit deines Lebens'),('Juli','Der Berg, auf den Jesus ging','Rückzug, der vorwärts bringt'),('August','Tiefe Wurzeln','Stärker als jeder Sturm'),('September','Next Level','Was Gott als Nächstes mit dir vorhat'),('Oktober','Seasons','Die Jahreszeiten unseres Lebens'),('November','Vor dem Morgengrauen','Die Hoffnung in der Dunkelheit')]
LINK={r[1]:r[0] for r in REIHEN}
reel=''.join(f'<figure>'+(f'<a href="#reihe-{LINK[t]}">' if t in LINK else '<div>')+f'{P(f"reihe{i+1:02d}","Titelbild "+t)}<figcaption><b>{t}</b><span>{m.replace("Jan","Januar").replace("Feb","Februar")}. {s}</span></figcaption>'+("</a>" if t in LINK else "</div>")+"</figure>" for i,(m,t,s) in reversed(list(enumerate(R))))
say=' '.join(f'<span>{w}</span>' for w in 'Church. ist eine christliche Freikirche aus Schwäbisch Gmünd mit dem Herzen für Menschen und ihre Geschichten. Wir sind eine Kirche, die für Jesus brennt.'.split())
tick=lambda s:'<div>'+f'<span>{s}</span>'*4+'</div>'
menu=[('wir','Über uns'),('treffen','Treffen'),('termine','Termine'),('messages','Messages'),('fragen/','Fragen'),('kontakt','Kontakt')]
ziel=lambda h:h if h.endswith('/') else '#'+h
weiter='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M4 12h16M13 5l7 7-7 7"/></svg>'
drei=''.join(f'<li><a href="fragen/#{i}"><span>{F[i]}</span>{weiter}</a></li>' for i in WOCHEN[0])
trios=json.dumps([[[i,F[i]] for i in w] for w in WOCHEN],ensure_ascii=False).replace('&','&amp;').replace("'",'&#39;')
play='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.2v13.6a.6.6 0 0 0 .92.5l10.4-6.8a.6.6 0 0 0 0-1L8.92 4.7A.6.6 0 0 0 8 5.2z"/></svg>'
neu=REIHEN[0];nv=neu[5][-1]
def reihe(r):
    sl,t,u,m,b,v=r
    f=''.join(f'<li><a class="folge" href="#message-{i}" data-id="{i}" data-t="{n}" data-r="{t}" data-d="{d}" data-b="{b}"><i>{play}</i><span>{n}</span><em>{d}</em></a></li>' for i,n,d in v)
    return f'<article class="reihe" id="reihe-{sl}"><div class="kopf">{P(b,"Titelbild "+t)}<h3>{t}</h3><p>{u+". " if u else ""}{m}, {len(v)} {"Message" if len(v)==1 else "Messages"}</p></div><ol>{f}</ol></article>'
html=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<title>CHURCH. Schwäbisch Gmünd</title>
<meta name="claude:search" content="Website der christlichen Freikirche CHURCH. in Schwäbisch Gmünd. Besucher erfahren, wer die Gemeinde ist, wann sie sich trifft, welche Termine und Themenreihen laufen und wie man den Treffpunkt erfragt. Große Schrift, bewegte Blüten, echte Fotos und viel Animation beim Scrollen. Auf einer eigenen Unterseite laufen alle Messages als Video, nach Themenreihen sortiert und durchsuchbar. Auch: Gemeinde, Kirche, Good News Friday, Welcome Night, Landingpage.">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="Church. ist eine christliche Freikirche aus Schwäbisch Gmünd. Jeden Freitag 19:30 Uhr, jeden zweiten Sonntag 10:30 Uhr. Du gehörst hierher.">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js')</script>
</head><body>
<div id="intro" aria-hidden="true">{echo}</div>
<script>/* Auftakt startet erst, wenn die Seite wirklich zu sehen ist */(()=>{{const h=document.documentElement;let ok=0;const los=()=>{{if(ok||document.hidden)return;ok=1;requestAnimationFrame(()=>setTimeout(()=>{{h.classList.add('go');dispatchEvent(new Event('auftakt'))}},150))}};const warte=Promise.race([document.fonts?document.fonts.load('650 40px "Inter Tight"').catch(()=>0):0,new Promise(r=>setTimeout(r,1200))]);warte.then(los);document.addEventListener('visibilitychange',()=>warte.then(los))}})()</script>

<header id="kopf"><a class="logo" href="#start" aria-label="CHURCH. Startseite">CHURCH.</a>
<nav aria-label="Hauptmenü">{''.join(f'<a href="{ziel(h)}">{t}</a>' for h,t in menu)}</nav>
<button id="open" aria-label="Menü öffnen" aria-expanded="false" aria-controls="menu"><span></span></button></header>
<div id="menu" role="dialog" aria-label="Menü"><button id="close">Schließen</button><ul>{''.join(f'<li style="--i:{i}"><a href="{ziel(h)}">{t}</a></li>' for i,(h,t) in enumerate(menu))}</ul></div>

<main>
<section id="start" data-nav="light"><canvas aria-hidden="true"></canvas>
<h1 class="in-load" aria-label="Du gehörst hierher"><span class="two"><span class="ln" style="--i:0"><span>Du</span></span><span class="ln" style="--i:1"><span>gehörst</span></span></span><span class="ln" style="--i:2"><span>hierher</span></span></h1>
<div class="bar up">
<details class="pick"><summary class="btn">Wann willst du kommen? <svg viewBox="0 0 14 9" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="m1 1 6 6 6-6"/></svg></summary>
<ul><li><a href="#freitag">Freitag <span id="w-fr">19:30 Uhr</span></a></li><li><a href="#sonntag">Sonntag <span id="w-so">10:30 Uhr</span></a></li><li><a href="#nights">Welcome Night <span id="w-wn">19:30 Uhr</span></a></li><li><a href="#kontakt">Treffpunkt erfragen</a></li></ul></details></div>
</section>

<section class="strip" data-nav="light" aria-label="Fotos aus der Gemeinde"><div data-run="-46">{''.join(P(n,a) for n,a in strip)}</div></section>

<section id="wir" class="paper" data-nav="dark"><p class="say">{say}</p>
<div class="duo">
<a class="up" href="#messages" style="--b:url(img/blume.jpg)"><span>Nicht vor Ort dabei?</span><strong>Messages ansehen</strong>{up}</a>

<a class="up" href="{IG}" style="--b:url(img/form.jpg);--i:1"><span>Recaps und Einblicke von jedem Freitag</span><strong>Mehr auf Instagram</strong>{up}</a></div></section>

<section id="insta" class="paper" data-nav="dark"><div class="grid">{''.join(P(n,a,'cut') for n,a in grid)}</div></section>

<section id="offen" class="black" data-nav="light"><h2 class="rv">{lines('Bei uns','musst du nicht','glauben, um','dazuzugehören')}</h2>
<div class="txt"><p class="lead up">Ob du neugierig auf den Glauben bist, nach langer Zeit zurückkommst oder bereit für etwas Größeres bist: Du bist hier willkommen.</p><a class="btn up" href="#treffen">So kannst du dabei sein</a></div>
<div class="trio"><div data-par=".05">{P('zwei','Zwei Männer mit Gitarre','cut')}</div><div data-par="-.07">{P('sofa','Drei Freunde mit Schnurrbärten','cut')}</div><div data-par=".1">{P('zettel','Eine Hand schreibt auf einen Zettel','cut')}</div></div></section>

<section id="fragen" class="paper" data-nav="dark"><div class="kopf"><h2 class="rv">{lines('Du darfst','fragen')}</h2>
<p class="up">Ehrliche Antworten in einfachen Worten. Über die großen Fragen reden wir auch jeden Freitag am Tisch.</p></div>
<div class="up" style="--i:1"><ul id="drei" data-trios='{trios}'>{drei}</ul><a class="btn dark" href="fragen/">Alle Fragen</a></div></section>

<div class="tick" data-nav="dark" aria-label="Glaube, Hoffnung und Liebe. Gott hat mehr für dich. Du gehörst hierher."><div aria-hidden="true" data-run="-70"><span>Glaube. Hoffnung. Liebe.</span></div><div aria-hidden="true" data-run="60"><span>Gott hat mehr für dich.</span></div><div aria-hidden="true" data-run="-85"><span>Du gehörst hierher.</span></div></div>

<section id="stapel">
<article class="card black" data-nav="light"><div class="t"><h2 class="rv">{lines('Wer wir','sind')}</h2><div class="lead"><p>Wir glauben daran, dass Gott mehr für dein Leben hat, als du erahnen kannst. Es gibt so viel mehr als das, was du siehst.</p><p>Ob du den Glauben zum ersten Mal erkundest oder eine Kirche suchst, die du Zuhause nennen kannst: Du gehörst hierher.</p></div></div>{P('bart2','Vier Freunde an einem Themenabend')}</article>
<article class="card blue" data-nav="light"><div class="t"><h2 class="rv">{lines('Was wir','glauben')}</h2><div class="lead"><p>Wir glauben, dass die Kirche dazu da ist, den Namen Jesus zu verkünden und ein Zuhause für alle zu schaffen, die keins haben.</p></div></div>{P('umarmung','Zwei Frauen umarmen sich')}</article>
<article class="card or" data-nav="dark"><div class="t"><h2 class="rv">{lines('Unsere','Mission')}</h2><div class="lead"><p>Unsere Mission ist es, eine Kirche zu sein, die im Glauben lebt, durch Liebe bekannt ist und eine Stimme der Hoffnung für die Welt ist.</p></div></div>{P('bart4','Drei Freunde, einer mit Daumen hoch')}</article>
</section>

<section id="werte" class="paper" data-nav="dark"><h2 class="rv">{lines('Unsere','Werte')}</h2>
<ol><li>Leidenschaftlich Gott zu lieben ist der Grund, warum Church. existiert.</li><li>Menschen zu lieben ist der Rahmen für alles, was wir tun.</li><li>Exzellenz in allem anzustreben, weil Gott das Beste von uns verdient.</li><li>Verantwortung zu übernehmen für das, was uns anvertraut wurde.</li><li>Struktur muss sich immer dem Geist unterordnen.</li></ol></section>

<section id="treffen" class="black" data-nav="light"><h2 class="rv">{lines('Hier treffen','wir uns')}</h2>
<div class="cards">
<article class="meet up" id="freitag">{P('tisch','Gemeinsames Essen am Freitagabend')}<div class="b"><div><h3>Good News Friday</h3><p class="when"><span>Jeden Freitag</span><span>19:30 Uhr</span></p>{ask("Good News Friday","am Freitag um 19:30 Uhr zum Good News Friday ")}</div><div><div class="mehr"><p>Die Woche ist geschafft und du musst den Abend nicht allein verbringen. Komm rein, setz dich dazu und iss mit uns.</p><p>Wir singen zusammen, hören eine Message und reden über die Frage des Abends. Danach wird gespielt und viel gelacht. Komm allein oder bring Freunde mit.</p></div><ul class="chips"><li>Essen</li><li>Lobpreis</li><li>Message</li><li>Frage des Abends</li><li>Spiele</li></ul></div></div></article>
<article class="meet up" id="sonntag" style="--i:1">{P('gitarre','Lobpreis mit Gitarre')}<div class="b"><div><h3>Church. Sunday</h3><p class="when"><span>Jeden zweiten Sonntag</span><span>10:30 Uhr</span></p>{ask("Church. Sunday","am Sonntag um 10:30 Uhr zur Church. Sunday ")}</div><div><div class="mehr"><p>Am Sonntag nehmen wir uns Zeit für Gott und füreinander. Wir beginnen mit Lobpreis und hören eine Message.</p><p>Du musst keine Lieder kennen und dich mit der Bibel nicht auskennen. Danach gibt es Kuchen, und dabei kommt man schnell ins Gespräch.</p></div><ul class="chips"><li>Lobpreis</li><li>Message</li><li>Kuchen</li><li>Gemeinschaft</li></ul></div></div></article>
</div></section>

<section id="nights" data-nav="light"><h2 aria-label="Welcome Nights"><span class="flip" aria-hidden="true"></span><span aria-hidden="true">Night</span></h2>
<p>Jedes Mal eine andere Küche, inspirierende Musik und eine Message, die bewegt. Gemeinsam feiern, echte Gemeinschaft erleben und neue Leute kennenlernen.</p>{ask("Welcome Night","zur nächsten Welcome Night ")}<a class="btn line" href="#termine">Nächste Termine</a></section>

<section id="termine" class="paper" data-nav="dark"><h2 class="rv">{lines('Termine')}</h2><p class="lab">Als Nächstes</p><div class="list" id="list"></div><details class="weiter" id="mehr" hidden><summary>Weitere Termine <span></span></summary><div class="list" id="list2"></div></details>
<div class="every"><p>Jeden Freitag<b>Good News Friday, 19:30 Uhr</b></p><p>Jeden zweiten Sonntag<b>Church. Sunday, 10:30 Uhr</b></p></div>{ask("","mal bei euch vorbei")}<p class="wa"><a class="btn dark" href="{WA}">WhatsApp-Kanal folgen</a><span>Termine und Flyer direkt aufs Handy</span></p></section>

<section id="message" class="black" data-nav="light"><h2 class="rv">{lines('Message')}</h2>
<div class="now"><figure>{P('reihe12','Titelbild Der Stern über dir','cut')}<figcaption><b>Der Stern über dir</b><span>Unsere Themenreihe im Dezember. Wie Gott dich dorthin führt, wo du hingehörst.</span></figcaption></figure>
<figure>{P('neuesland','Titelbild Neues Land','cut')}<figcaption><b>Neues Land</b><span>Ab Januar. Es ist Zeit für mehr.</span></figcaption></figure></div>
<div class="head"><h3>Alle Themenreihen 2026</h3><div class="arr"><button id="prev" aria-label="Zurück"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4"><path d="m12 4-6 6 6 6"/></svg></button><button id="nxt" aria-label="Weiter"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4"><path d="m8 4 6 6-6 6"/></svg></button></div></div>
<div class="reel" id="reel" tabindex="0" aria-label="Themenreihen 2026">{reel}</div>
<div class="row"><a class="btn" href="#messages">Alle Messages ansehen</a><a class="btn line" href="{YT}">YouTube Kanal</a></div></section>

<section id="erwartet" class="blue" data-nav="light"><h2>Was dich erwartet</h2>
<ul><li>Eine Gemeinschaft, die lebendig, kreativ und einladend ist</li><li>Lebendige Lobpreis&shy;musik</li><li>Eine Botschaft, die dich in eine größere Zukunft einlädt</li><li>Kein Druck, nur offene Türen</li></ul></section>

<section id="kontakt" class="black" data-nav="light"><h2 class="rv">{lines('See you','soon')}</h2>
<p class="lead up" style="margin-top:28px">Schreib uns und wir schicken dir unseren Treffpunkt.</p>
<div class="direkt">{two(("","mal bei euch vorbei"))}</div>
<div class="cols"><div><b>Seite</b><a href="#wir">Über uns</a><a href="#werte">Werte</a><a href="#termine">Termine</a><a href="#messages">Messages</a><a href="fragen/">Fragen</a></div><div><b>Treffen</b><a href="#freitag">Freitag 19:30</a><a href="#sonntag">Sonntag 10:30</a><a href="#nights">Welcome Nights</a></div><div><b>Folgen</b><a href="{IG}">Instagram</a><a href="{YT}">YouTube</a><a href="{WA}">WhatsApp-Kanal</a></div><div><b>Ort</b><span>Schwäbisch Gmünd</span></div></div></section>
</main>
<section id="messages" class="black" data-nav="light" hidden>
<h1 class="rv">{lines('Messages')}</h1>
<div class="kino"><div class="bild" id="bild"><img id="poster" src="img/{neu[4]}.jpg" alt=""><button id="play" aria-label="Video abspielen">{play}</button></div>
<div class="info"><p class="tag" id="vr">Neueste Message, {neu[1]}</p><h2 id="vt">{nv[1]}</h2><p id="vd">{nv[2]} Minuten</p><div class="row"><button class="btn" id="weiter">Nächste Message</button><a class="btn line" id="yt" href="https://www.youtube.com/watch?v={nv[0]}">Auf YouTube öffnen</a></div><p class="klein">Beim Abspielen wird das Video von YouTube geladen. Dabei gelten die Datenschutzhinweise von Google.</p></div></div>
<div class="suche"><label for="suche">Message suchen</label><input id="suche" type="search" placeholder="Zum Beispiel Frieden oder Golden" autocomplete="off"><p id="treffer" aria-live="polite">{sum(len(r[5]) for r in REIHEN)} Messages in {len(REIHEN)} Reihen</p></div>
<div id="reihen">{''.join(map(reihe,REIHEN))}</div>
</section>
<div id="vorhang" aria-hidden="true"></div>
<footer data-nav="light"><div class="end">{echo}</div><p><span>© CHURCH. 2026</span><span>Gott hat mehr für dich</span></p></footer>
<script src="hero.js"></script><script src="app.js"></script>
</body></html>'''
open('index.html','w').write(html)
