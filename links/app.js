{
const $=s=>document.querySelector(s),still=false;

/* Termine: hier neue Einträge ergänzen. Vergangene verschwinden von selbst. */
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
const list=naechst;
$('#termine').innerHTML=list.map(e=>`<li><img src="img/${e.img}.jpg" alt=""><div><b>${e.n}</b><span>${day(e.d)===day(now)?'Heute':f(e.d,{weekday:'short',day:'numeric',month:'long'})}, ${e.zeit===false?'Uhrzeit folgt':f(e.d,{hour:'2-digit',minute:'2-digit'})+'&nbsp;Uhr'}</span></div></li>`).join('');
if(!list.length)$('#demnaechst').hidden=true;

$('#copy').onclick=async e=>{const b=e.currentTarget;try{await navigator.clipboard.writeText('church.gmuend@gmail.com');b.textContent='Kopiert'}catch{b.textContent='Bitte markieren'}setTimeout(()=>b.textContent='Kopieren',2200)};

/* Lebende Blüte im Hintergrund, gleich wie auf der Webseite */
const cv=$('#bg canvas'),gl=cv.getContext('webgl',{antialias:false,alpha:false});let draw=null;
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
    const m=[.5,.5],to=[.6,.55];window.addEventListener('pointermove',e=>{to[0]=e.clientX/cv.clientWidth;to[1]=1-e.clientY/cv.clientHeight});
    const HOLD=6.5,FADE=1.9;
    draw=t=>{if(!tex[0])return;const N=HERO.length,c=HOLD+FADE,i=Math.floor(t/c)%N,j=(i+1)%N,l=t%c;let p=l>HOLD?(l-HOLD)/FADE:0;p=p*p*(3-2*p);if(!tex[i]||!tex[j])p=0;
      m[0]+=(to[0]-m[0])*.05;m[1]+=(to[1]-m[1])*.05;
      gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,tex[i]||tex[0]);gl.activeTexture(gl.TEXTURE1);gl.bindTexture(gl.TEXTURE_2D,tex[j]||tex[0]);
      gl.uniform1f(U.t,t);gl.uniform1f(U.p,p);gl.uniform1f(U.fa,HERO[i].f);gl.uniform1f(U.fb,HERO[j].f);gl.uniform1f(U.v,0.);gl.uniform2f(U.r,cv.width,cv.height);gl.uniform2f(U.m,m[0],m[1]);gl.drawArrays(gl.TRIANGLES,0,3)};
  }
}
if(!draw)cv.style.display='none';
const t0=performance.now(),loop=T=>{if(draw&&!document.hidden)draw(Math.max(0,T-t0)/1000);requestAnimationFrame(loop)};
if(!still)requestAnimationFrame(loop);
}
