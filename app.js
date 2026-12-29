{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const still=false;

/* ---------- Termine: hier neue Einträge ergänzen. Vergangene verschwinden von selbst. ---------- */
const TERMINE=[
  {t:'2026-12-18T19:30:00+01:00',n:'Christmas Night',img:'christmas'},
  {t:'2026-12-27T10:30:00+01:00',n:'Church. Sunday',img:'reihe12'},
  {t:'2027-01-01T19:30:00+01:00',n:'Good News Friday',img:'tisch'},
  {t:'2027-01-08T19:30:00+01:00',n:'New Year Night',img:'newyear'},
  {t:'2027-01-16T19:30:00+01:00',n:'Worship Night',img:'worship'},
  {t:'2027-01-17T10:30:00+01:00',n:'Church. Sunday',img:'kuchen'},
  {t:'2027-01-23T12:00:00+01:00',n:'Schwarzlicht-Minigolf',img:'lachen',zeit:false},
  {t:'2027-01-31T10:30:00+01:00',n:'Church. Sunday',img:'kuchen'},
];
const f=(d,o)=>new Intl.DateTimeFormat('de-DE',{timeZone:'Europe/Berlin',...o}).format(d);
const day=d=>f(d,{year:'numeric',month:'numeric',day:'numeric'}),now=new Date();
/* Normale Good News Fridays (jeden Freitag 19:30) und Sundays im Zwei-Wochen-Takt ab ANKER erzeugt die Seite selbst.
   In TERMINE gehören nur besondere Abende, Events und abweichende Sundays. Ein Eintrag am Freitagabend ersetzt dort den normalen GNF.
   Fällt etwas aus, das Datum in AUSFALL eintragen. */
const AUSFALL=['2026-12-25'],ANKER='2027-01-17';
const iso=d=>f(d,{year:'numeric'})+'-'+f(d,{month:'2-digit'})+'-'+f(d,{day:'2-digit'});
const um=(t,h)=>{const w=new Date(`${t}T${h}:00+01:00`);return f(w,{hour:'2-digit'}).slice(0,2)===h.slice(0,2)?w:new Date(`${t}T${h}:00+02:00`)};
const wt=t=>new Date(t+'T12:00:00Z').getUTCDay(),std=d=>parseInt(f(d,{hour:'2-digit',hourCycle:'h23'}));
const kommend=TERMINE.map(e=>({...e,d:new Date(e.t)})).filter(e=>+e.d+4*36e5>+now);
const istFr=e=>wt(iso(e.d))===5&&std(e.d)>=17,istSo=e=>/sunday/i.test(e.n),normal=e=>e.gnf||/^good news friday$/i.test(e.n);
const plan=[...kommend];
for(let i=0;i<70;i++){const t=iso(new Date(+now+i*864e5));if(AUSFALL.includes(t))continue;const da=k=>kommend.some(e=>iso(e.d)===t&&k(e));
  if(wt(t)===5&&!da(istFr))plan.push({n:'Good News Friday',img:'tisch',d:um(t,'19:30'),gnf:true});
  if(wt(t)===0&&t>=ANKER&&Math.round((Date.parse(t)-Date.parse(ANKER))/864e5)%14===0&&!da(istSo))plan.push({n:'Church. Sunday',img:'kuchen',d:um(t,'10:30')});}
const bald=plan.filter(e=>+e.d+4*36e5>+now&&!AUSFALL.includes(iso(e.d))).sort((a,b)=>a.d-b.d),grenze=+now+42*864e5;
const naechst=[bald.find(istFr),bald.find(istSo),bald.find(e=>!istFr(e)&&!istSo(e)&&+e.d<grenze)].filter(Boolean).sort((a,b)=>a.d-b.d);
const zeile=e=>`<div class="ev"><div class="d">${f(e.d,{day:'numeric'}).replace('.','')}<small>${f(e.d,{weekday:'short'}).replace('.','')}, ${f(e.d,{month:'short'}).replace('.','')}</small></div><div class="n">${day(e.d)===day(now)?'<span class="now">Heute</span><br>':''}${e.n}</div><div class="h">${e.zeit===false?'folgt':f(e.d,{hour:'2-digit',minute:'2-digit'})}</div><img src="img/${e.img}.jpg" alt="" loading="lazy"></div>`;
$('#list').innerHTML=naechst.map(zeile).join('');
/* Aufklappen: Sundays, besondere Nights und Events der nächsten sechs Wochen, ohne die normalen Freitage */
const weitere=bald.filter(e=>!naechst.includes(e)&&!normal(e)&&+e.d<grenze);
$('#list2').innerHTML=weitere.map(zeile).join('');$('#mehr').hidden=!weitere.length;$('#mehr summary span').textContent=weitere.length;

/* ---------- „Wann willst du kommen?“ kennt immer das nächste Datum ---------- */
const tage=[...Array(60).keys()].map(i=>iso(new Date(+now+i*864e5))).filter(t=>!AUSFALL.includes(t));
const offen=d=>+d+3*36e5>+now;
const wann={fr:tage.filter(t=>wt(t)===5&&!TERMINE.some(e=>/night/i.test(e.n)&&e.t.startsWith(t))).map(t=>um(t,'19:30')).find(offen),
  so:[...kommend.filter(e=>/sunday/i.test(e.n)).map(e=>e.d),...tage.filter(t=>wt(t)===0&&t>=ANKER&&Math.round((Date.parse(t)-Date.parse(ANKER))/864e5)%14===0).map(t=>um(t,'10:30'))].filter(offen).sort((a,b)=>a-b)[0],
  wn:kommend.find(e=>/night/i.test(e.n)&&wt(iso(e.d))===5)?.d};
for(const[k,d]of Object.entries(wann)){const el=$('#w-'+k);if(!d){el.textContent='Termin folgt';continue}
  el.textContent=(day(d)===day(now)?'Heute':`${f(d,{day:'numeric'}).replace('.','')}. ${f(d,{month:'long'}).slice(0,3)}`)+` um ${f(d,{hour:'2-digit',minute:'2-digit'})} Uhr`}
/* Das gewählte Datum steht dann auch schon in der vorbereiteten E-Mail */
for(const[id,d,w]of[['#freitag',wann.fr,'Freitag'],['#sonntag',wann.so,'Sonntag']]){const a=$(id+' .two a[href^="mailto"]');if(a&&d)a.href=a.href.replace(encodeURIComponent(`am ${w} um`),encodeURIComponent(`am ${w}, ${f(d,{day:'numeric',month:'long'})} um`))}

/* ---------- Menü ---------- */
const menu=$('#menu'),open=$('#open');
const toggle=on=>{menu.classList.toggle('on',on);open.setAttribute('aria-expanded',on);document.body.style.overflow=on?'hidden':'';(on?$('#close'):open).focus({preventScroll:true})};
open.onclick=()=>toggle(true);$('#close').onclick=()=>toggle(false);
$$('#menu a').forEach(a=>a.onclick=()=>toggle(false));
addEventListener('keydown',e=>{if(e.key==='Escape'){if(menu.classList.contains('on'))toggle(false);$('.pick').open=false}});
document.addEventListener('click',e=>{const p=$('.pick');if(p.open&&(!p.contains(e.target)||e.target.closest('li')))p.open=false});

/* ---------- Adresse kopieren ---------- */
$$('.cp').forEach(b=>b.onclick=async()=>{try{await navigator.clipboard.writeText('church.gmuend@gmail.com');b.textContent='Kopiert'}catch{b.textContent='Bitte markieren'}setTimeout(()=>b.textContent='Kopieren',2200)});

/* ---------- Wer oben ein Treffen wählt, landet direkt auf dem Knopf dazu ---------- */
$$('.pick a[href^="#"]').forEach(a=>a.addEventListener('click',()=>{const z=$(a.getAttribute('href'));if(z?.classList.contains('meet')){z.classList.remove('ziel');void z.offsetWidth;z.classList.add('ziel')}}));
$$('.ask').forEach(d=>d.addEventListener('toggle',()=>{if(d.open){$$('.ask').forEach(o=>{if(o!==d)o.open=false});const r=d.getBoundingClientRect();if(r.bottom>innerHeight-12)scrollBy({top:r.bottom-innerHeight+24,behavior:still?'auto':'smooth'})}measure()}));

/* ---------- Themenreihen blättern ---------- */
const reel=$('#reel'),go=s=>reel.scrollBy({left:s*(reel.firstElementChild.offsetWidth+16),behavior:still?'auto':'smooth'});
$('#prev').onclick=()=>go(-1);$('#nxt').onclick=()=>go(1);
reel.onkeydown=e=>{if(e.key==='ArrowRight'){e.preventDefault();go(1)}if(e.key==='ArrowLeft'){e.preventDefault();go(-1)}};

/* ---------- Einblenden beim Scrollen ---------- */
const seen=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');seen.unobserve(e.target)}}),{rootMargin:'0px 0px -9% 0px'});
$$('.rv,.up,.cut').forEach(e=>{if(e.matches('.cut')){/* ganz weggeschnittene Bilder melden sich nicht, also Eltern beobachten */const w=new IntersectionObserver(x=>{if(x.some(i=>i.isIntersecting)){e.classList.add('in');w.disconnect()}},{rootMargin:'0px 0px -6% 0px'});w.observe(e.parentElement)}else seen.observe(e)});
const auf=()=>{$('.in-load').classList.add('in');$('#start .bar').classList.add('in')};document.documentElement.classList.contains('go')?auf():addEventListener('auftakt',auf);

/* Fotoraster: auf dem Handy wird das Bild in der Mitte farbig */
if(!matchMedia('(hover:hover)').matches){const hot=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('hot',e.isIntersecting)),{rootMargin:'-30% 0px -30% 0px'});$$('.grid .ph').forEach(e=>hot.observe(e))}

/* ---------- Welcome Night Wortwechsel ---------- */
const nights=['Welcome','Christmas','American','Mexican','Greek','Chinese','Western','Spanish','French','Welcome'],flip=$('.flip');
flip.innerHTML=nights.map(n=>`<span>${n}</span>`).join('');let ni=0;
const turn=(i,quick)=>[...flip.children].forEach(s=>{s.style.transition=quick?'none':'';s.style.transform=`translateY(${-i*100}%)`});
if(!still)setInterval(()=>{ni++;turn(ni);if(ni===nights.length-1)setTimeout(()=>{ni=0;turn(0,true)},900)},1500);

/* ---------- Laufbänder: Inhalt verdoppeln, Tempo folgt dem Scrollen ---------- */
const runs=$$('[data-run]').map(el=>{const kids=[...el.children];let n=0;
  const need=()=>el.scrollWidth<innerWidth*1.2+el.scrollWidth/(n+1);
  do{kids.forEach(k=>{const c=k.cloneNode(true);c.setAttribute('aria-hidden','true');$$('img',c).forEach(i=>i.alt='');el.append(c)});n++}while(need()&&n<8);
  return{el,v:+el.dataset.run,x:0,n:n+1,w:0}});
const words=$$('.say span'),wishes=$$('#erwartet li'),pars=$$('[data-par]').map(el=>({el,s:+el.dataset.par})),cards=$$('.card'),navs=$$('[data-nav]'),head=$('#kopf'),foot=$('footer'),end=$('.end .echo');
const measure=()=>{runs.forEach(r=>{const g=parseFloat(getComputedStyle(r.el).columnGap)||0;r.w=(r.el.scrollWidth+g)/r.n});cards.forEach(c=>c.style.top=Math.min(0,innerHeight-c.offsetHeight)+'px')};
measure();addEventListener('resize',measure);addEventListener('load',measure);document.fonts?.ready.then(measure);

let last=scrollY,vel=0,prevT=performance.now(),away=0;
const onScroll=()=>{const y=scrollY,H=innerHeight;
  const cur=navs.filter(n=>{const r=n.getBoundingClientRect();return r.top<=36&&r.bottom>36}).pop();if(cur)head.classList.toggle('dark',cur.dataset.nav==='dark');
  if(Math.abs(y-away)>8){head.classList.toggle('hide',y>away&&y>H*.6);away=y}
  const a=$('.say').getBoundingClientRect(),p=(H*.82-a.top)/(a.height+H*.22);words.forEach((w,i)=>w.classList.toggle('on',i/words.length<p));
  wishes.forEach(w=>w.classList.toggle('on',w.getBoundingClientRect().top<H*.72));
  if(!still){pars.forEach(o=>{const r=o.el.parentElement.getBoundingClientRect();o.el.style.transform=`translate3d(0,${(r.top+r.height/2-H/2)*o.s}px,0)`});
    const fr=foot.getBoundingClientRect();end.style.setProperty('--e',Math.max(0,Math.min(1,(fr.bottom-H)/fr.height*1.15))*.17)}};
addEventListener('scroll',onScroll,{passive:true});onScroll();

/* ---------- Zwei Seiten: Startseite und Messages ---------- */
const haus=$('main'),saal=$('#messages'),bild=$('#bild'),folgen=$$('.folge'),vorhang=$('#vorhang');let aktiv=null,spiel=false,erst=true;
const stopp=()=>{$$('iframe,.nein',bild).forEach(e=>e.remove());$('#play').hidden=false};
const waehle=a=>{aktiv=a;stopp();folgen.forEach(f=>f.classList.toggle('an',f===a));$('#poster').src=`img/${a.dataset.b}.jpg`;$('#vr').textContent=a.dataset.r;$('#vt').textContent=a.dataset.t;$('#vd').textContent=a.dataset.d+' Minuten';$('#yt').href='https://www.youtube.com/watch?v='+a.dataset.id};
/* In der Claude-Vorschau sind fremde Videos gesperrt, auf der echten Domain laufen sie hier */
const gesperrt=()=>{stopp();$('#play').hidden=true;const d=document.createElement('div');d.className='nein';d.innerHTML=`<p>In dieser Vorschau kann das Video nicht laufen. Auf eurer eigenen Domain spielt es genau hier.</p><a class="btn" href="${$('#yt').href}">Auf YouTube ansehen</a>`;bild.append(d)};
const spiele=()=>{stopp();if(location.protocol==='file:'||/claude|anthropic/.test(location.hostname))return gesperrt();$('#play').hidden=true;const f=document.createElement('iframe');f.title=aktiv.dataset.t;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';f.src=`https://www.youtube-nocookie.com/embed/${aktiv.dataset.id}?autoplay=1&rel=0&playsinline=1&hl=de`;bild.append(f)};
document.addEventListener('securitypolicyviolation',e=>{if(/youtube/.test(e.blockedURI))gesperrt()});
$('#play').onclick=spiele;folgen.forEach(a=>a.addEventListener('click',e=>{spiel=true;if(location.hash===a.getAttribute('href')){e.preventDefault();route()}}));
$('#weiter').onclick=()=>{const i=folgen.indexOf(aktiv),r=aktiv.closest('.reihe'),n=aktiv.closest('li').nextElementSibling;const z=n?n.querySelector('.folge'):(r.nextElementSibling||$('.reihe')).querySelector('.folge');spiel=true;location.hash=z.getAttribute('href')};
const zu=(e,sm)=>e.scrollIntoView({behavior:sm&&!still?'smooth':'instant',block:'start'});
const route=()=>{const h=decodeURIComponent(location.hash.slice(1)),v=h.startsWith('message-')?folgen.find(f=>f.dataset.id===h.slice(8)):null,z=h?document.getElementById(h):null,P=!!v||h==='messages'||!!(z&&saal.contains(z)),wechsel=P===saal.hidden;
  const tu=()=>{saal.hidden=!P;haus.hidden=P;if(wechsel)measure();
    if(P){if(v)waehle(v);if(v)zu($('.kino'),!wechsel);else if(z&&z!==saal)zu(z,!wechsel);else scrollTo({top:0,behavior:'instant'});if(v&&spiel)spiele()}
    else{stopp();if(z)zu(z,!wechsel);else if(wechsel)scrollTo({top:0,behavior:'instant'})}
    spiel=false;away=scrollY;head.classList.remove('hide');onScroll()};
  if(wechsel&&!erst&&!still){vorhang.classList.remove('zu');void vorhang.offsetWidth;vorhang.classList.add('zu');setTimeout(tu,430)}else tu();erst=false};
aktiv=$('.reihe').querySelector('li:last-child .folge');aktiv.classList.add('an');addEventListener('hashchange',route);if(location.hash)route();else erst=false;
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
$('#suche').oninput=e=>{const q=norm(e.target.value.trim());let n=0;$$('.reihe').forEach(r=>{const ganz=norm($('h3',r).textContent).includes(q);let k=0;$$('li',r).forEach(l=>{const ja=ganz||norm(l.textContent).includes(q);l.hidden=!ja;k+=ja});r.hidden=!k;n+=k});$('#treffer').textContent=q?(n?(n===1?'1 Message gefunden':n+' Messages gefunden'):'Nichts gefunden. Probier ein anderes Wort.'):`${folgen.length} Messages in ${$$('.reihe').length} Reihen`};

/* ---------- Startszene: lebende Blüte (WebGL) ---------- */
const cv=$('#start canvas'),gl=cv.getContext('webgl',{antialias:false,alpha:false});let draw=null;
if(gl&&window.HERO){
  const fs=`precision highp float;uniform sampler2D A,B;uniform float t,p,fa,fb,v;uniform vec2 r,m;
  float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}
  float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  vec2 cov(vec2 u,float c){vec2 q=u-.5;float a=r.x/r.y;
    if(a<1.){q=vec2(q.y,-q.x);a=1./a;}
    if(a>1.7778)q.y*=1.7778/a;else q.x*=a/1.7778;
    float lim=.5-.5*min(1.,a/1.7778);q*=.92;q.x+=clamp(c-.5,-lim,lim);return q+.5;}
  void main(){vec2 u=gl_FragCoord.xy/r;float asp=r.x/r.y;
    float a=n(u*2.1+vec2(t*.10,-t*.07)),b=n(u*3.3-vec2(t*.08,t*.11)+9.);
    vec2 d=normalize(vec2(.8,.6)+.5*vec2(a-.5,b-.5));
    float near=exp(-dot((u-m)*vec2(asp,1.),(u-m)*vec2(asp,1.))*7.);
    float k=sin(p*3.14159),s=.006+.04*a+near*.07+k*.42+min(.16,v);
    vec2 w=u+.035*vec2(a-.5,b-.5)*(1.+near*3.);w.x+=.012*sin(t*.35);
    vec3 c1=vec3(0),c2=vec3(0);float j=h(gl_FragCoord.xy)*.5;
    for(int i=0;i<9;i++){vec2 q=w-d*s*((float(i)+j)/9.-.35);c1+=texture2D(A,cov(q,fa)).rgb;if(p>0.)c2+=texture2D(B,cov(q,fb)).rgb;}
    float e=smoothstep(.0,1.,clamp(p*1.7-.7*a,0.,1.));vec3 c=mix(c1,c2,p>0.?e:0.)/9.;
    c=mix(vec3(dot(c,vec3(.3,.6,.1))),c,1.16);c+=(h(gl_FragCoord.xy+fract(t)*91.)-.5)*.085;gl_FragColor=vec4(c,1);}`;
  const sh=(ty,s)=>{const o=gl.createShader(ty);gl.shaderSource(o,s);gl.compileShader(o);return o},pr=gl.createProgram();
  gl.attachShader(pr,sh(gl.VERTEX_SHADER,'attribute vec2 q;void main(){gl_Position=vec4(q,0,1);}'));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,fs));gl.linkProgram(pr);
  if(gl.getProgramParameter(pr,gl.LINK_STATUS)){
    gl.useProgram(pr);gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const q=gl.getAttribLocation(pr,'q');gl.enableVertexAttribArray(q);gl.vertexAttribPointer(q,2,gl.FLOAT,false,0,0);
    const U={};for(const k of['A','B','t','p','fa','fb','v','r','m'])U[k]=gl.getUniformLocation(pr,k);gl.uniform1i(U.A,0);gl.uniform1i(U.B,1);
    const tex=[];HERO.forEach((o,i)=>{const im=new Image;im.onload=()=>{const x=gl.createTexture();gl.activeTexture(gl.TEXTURE2);gl.bindTexture(gl.TEXTURE_2D,x);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im);for(const[k,v]of[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR]])gl.texParameteri(gl.TEXTURE_2D,k,v);tex[i]=x;if(still&&i===0)draw(0)};im.src=o.src});
    const size=()=>{const s=Math.min(devicePixelRatio||1,2)*.55;cv.width=Math.round(cv.clientWidth*s);cv.height=Math.round(cv.clientHeight*s);gl.viewport(0,0,cv.width,cv.height)};size();addEventListener('resize',()=>{size();if(still)draw(0)});
    const m=[.5,.5],to=[.6,.55];$('#start').addEventListener('pointermove',e=>{to[0]=e.clientX/cv.clientWidth;to[1]=1-e.clientY/cv.clientHeight});
    const HOLD=6.5,FADE=1.9;
    draw=t=>{if(!tex[0])return;const N=HERO.length,c=HOLD+FADE,i=Math.floor(t/c)%N,j=(i+1)%N,l=t%c;let p=l>HOLD?(l-HOLD)/FADE:0;p=p*p*(3-2*p);if(!tex[i]||!tex[j])p=0;
      m[0]+=(to[0]-m[0])*.05;m[1]+=(to[1]-m[1])*.05;
      gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex[i]||tex[0]);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tex[j]||tex[0]);
      gl.uniform1f(U.t,t);gl.uniform1f(U.p,p);gl.uniform1f(U.fa,HERO[i].f);gl.uniform1f(U.fb,HERO[j].f);gl.uniform1f(U.v,Math.abs(vel)*.0035);gl.uniform2f(U.r,cv.width,cv.height);gl.uniform2f(U.m,m[0],m[1]);gl.drawArrays(gl.TRIANGLES,0,3)};
  }
}
if(!draw)cv.style.display='none';

/* ---------- Ein gemeinsamer Takt ---------- */
const t0=performance.now();
const tickF=T=>{const dt=Math.min(.05,(T-prevT)/1000);prevT=T;vel+=((scrollY-last)-vel)*.14;last=scrollY;
  runs.forEach(r=>{if(!r.w)return;const b=r.el.getBoundingClientRect();if(b.bottom<-50||b.top>innerHeight+50)return;
    r.x+=(r.v+Math.sign(r.v)*Math.abs(vel)*14)*dt;r.x=((r.x%r.w)-r.w)%r.w;r.el.style.transform=`translate3d(${r.x}px,0,0) skewX(${Math.max(-7,Math.min(7,-vel*.12))}deg)`});
  if(draw&&scrollY<innerHeight&&!document.hidden)draw(Math.max(0,T-t0)/1000);
  requestAnimationFrame(tickF)};
if(!still)requestAnimationFrame(tickF);

/* ---------- Fragen: jede Woche drei andere, die Trios stehen in quelle/fragen.py ---------- */
const trios=JSON.parse($('#drei').dataset.trios),trio=trios[Math.floor((+now/864e5+3)/7)%trios.length];
$$('#drei a').forEach((a,i)=>{a.href='fragen/#'+trio[i][0];$('span',a).textContent=trio[i][1]});
}
