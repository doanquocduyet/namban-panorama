/* Bản đồ Nam Ban 3D. Dữ liệu: /data/ban-do/. Không có WebGL hoặc tải lỗi thì ảnh tĩnh vẫn nằm đó. */
(function(){
'use strict';
var bd=document.getElementById('bd');if(!bd)return;
var EN=(document.documentElement.lang||'vi').indexOf('en')===0,G='/data/ban-do/';
var $=function(s){return bd.querySelector(s)},san=$('.bd-san'),anhT=$('.bd-anh'),nh=$('.bd-nh'),goi=$('.bd-goi'),lopB=[].slice.call(bd.querySelectorAll('.bd-lop button'));
var CH=EN?{dl:'Da Lat<small>about 1,500 m</small>',nb:'Nam Ban<small>800–1,000 m</small>',deo:'Ta Nung Pass',sb:'Lien Khuong airport',tl:'Tuyen Lam Lake',k1:'about 25 km',k2:'about 20 km',tt:'Town centre',tv:'Elephant Falls',tg:'Buckwheat hill',ml:'Me Linh',dt:'Dong Thanh',gl:'Gia Lam',a:'to Da Lat',b:'to the airport',keo:'Drag to turn the map',tai:'Loading the 3D map',mo:'Open the 3D map',m1:'Da Lat 1,500 m',m2:'Ta Nung Pass',m3:'Nam Ban',m4:'about 25 km'}
:{dl:'Đà Lạt<small>khoảng 1.500 m</small>',nb:'Nam Ban<small>800–1.000 m</small>',deo:'Đèo Tà Nung',sb:'Sân bay Liên Khương',tl:'Hồ Tuyền Lâm',k1:'khoảng 25 km',k2:'khoảng 20 km',tt:'Trung tâm',tv:'Thác Voi',tg:'Đồi tam giác mạch',ml:'Mê Linh',dt:'Đông Thanh',gl:'Gia Lâm',a:'đi Đà Lạt',b:'đi sân bay',keo:'Kéo để xoay bản đồ',tai:'Đang dựng bản đồ 3D',mo:'Mở bản đồ 3D',m1:'Đà Lạt 1.500 m',m2:'đèo Tà Nung',m3:'Nam Ban',m4:'khoảng 25 km'};
var IT=matchMedia('(prefers-reduced-motion:reduce)').matches,lop='noi',D=null,B3=null,MC=null;
function nho(){return innerWidth<=900}
/* khung ảnh 4:3 — ảnh tĩnh và máy quay 3D dùng chung khung này */
var K={x:0,y:0,w:1,h:1};
function khung(){var W=san.clientWidth,H=san.clientHeight;if(nho()){K.w=Math.min(W*1.14,H*4/3*1.05);K.h=K.w*.75;K.x=(W-K.w)/2;K.y=(H-K.h)/2+8}else{var L=Math.max(40,(W-1320)/2)+430,R=W-L;K.w=Math.min(R*1.06,H*4/3*1.02);K.h=K.w*.75;K.x=L+(R-K.w)/2;K.y=(H-K.h)/2-14}
 anhT.style.cssText='left:'+K.x+'px;top:'+K.y+'px;width:'+K.w+'px;height:'+K.h+'px';var s=san.style;s.setProperty('--cx',K.x+K.w/2+'px');s.setProperty('--cy',K.y+K.h/2+'px');s.setProperty('--mx',K.w*.6+'px');s.setProperty('--my',K.h*.6+'px')}
khung();
/* mặt cắt độ cao */
function matCat(){var v=$('.bd-mc svg');if(!v||!D||!v.clientWidth)return;var W=v.clientWidth,H=v.clientHeight,p=D.profile,q=p.map(function(_,i){var a=0,n=0;for(var k=-3;k<=3;k++)if(p[i+k]!=null){a+=p[i+k];n++}return a/n}),x=function(i){return i/(p.length-1)*W},y=function(h){return H-20-(h-850)/680*(H-44)},L=q.map(function(h,i){return(i?'L':'M')+x(i).toFixed(1)+' '+y(h).toFixed(1)}).join('');
 v.innerHTML='<path d="'+L+'L'+W+' '+(H-18)+'L0 '+(H-18)+'Z" fill="#dcd2bb"/><path d="'+L+'" fill="none" stroke="#f26e22" stroke-width="2.5" stroke-linejoin="round"/><g font-family="Be Vietnam Pro,sans-serif" font-size="12.5" fill="#1a1815"><text x="0" y="'+(y(q[0])-9)+'" font-weight="500">'+CH.m1+'</text><text x="'+(x(47)+8)+'" y="'+(y(q[47])-10)+'">'+CH.m2+'</text><text x="'+W+'" y="'+(y(q[100])-10)+'" text-anchor="end" font-weight="500">'+CH.m3+'</text><text x="'+W+'" y="'+(H-2)+'" text-anchor="end" fill="#6e6759">'+CH.m4+'</text></g><circle r="5.5" fill="#f26e22" stroke="#fff" stroke-width="2.5" cx="0" cy="'+y(q[0])+'"/>';MC={x:x,y:y,q:q,c:v.querySelector('circle')}}
bd.dataset.lop='noi';
function chon(k){lop=k;lopB.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===k)});[].forEach.call(bd.querySelectorAll('.bd-p'),function(p){p.hidden=p.dataset.l!==k});if(k==='noi')matCat();if(B3)B3();else if(k!=='noi')dung()}
lopB.forEach(function(b){b.addEventListener('click',function(){chon(b.dataset.l)})});
fetch(G+'ban-do.json').then(function(r){return r.json()}).then(function(d){D=d;matCat()}).catch(function(){});
var c0=document.createElement('canvas');if(!(c0.getContext('webgl2'))){$('.bd-lop').hidden=true;$('.bd-lop').style.display='none';goi.remove();addEventListener('resize',khung);return}
var dang=null;function dung(){return dang||(goi.textContent=CH.tai,dang=chay().catch(function(e){goi.classList.add('an');if(window.console)console.warn('ban-do-3d',e)}))}
if(navigator.connection&&navigator.connection.saveData){var nb=document.createElement('button');nb.type='button';nb.className='bd-goi';nb.textContent=CH.mo;goi.replaceWith(nb);goi=nb;nb.addEventListener('click',dung)}
else if(document.readyState==='complete')dung();else addEventListener('load',dung);
var roKhung=new ResizeObserver(function(){khung();matCat()});roKhung.observe(san);

async function chay(){
if(!D)D=await(await fetch(G+'ban-do.json')).json();
const T=await import(G+'three-r170.module.min.js');
const R=new T.WebGLRenderer({antialias:true,alpha:true});R.setPixelRatio(Math.min(devicePixelRatio,2));R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.shadowMap.autoUpdate=false;san.insertBefore(R.domElement,nh);
const S=new T.Scene(),C=new T.PerspectiveCamera(24,4/3,100,300000);C.up.set(0,0,1);const EX=1.9,Z0=800;
const anh=u=>new Promise((o,x)=>{const i=new Image();i.onload=()=>o(i);i.onerror=x;i.src=G+u});
async function cao(u,k){const i=await anh(u),c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);const a=x.getImageData(0,0,i.width,i.height).data,h=new Float32Array(i.width*i.height);for(let j=0;j<h.length;j++)h[j]=((a[j*4]*256+a[j*4+1])/10-Z0)*EX;const W=i.width,H=i.height,ox=k.ox||0,oy=k.oy||0;
 return{h,W,H,k,z(px,py){const u=((px-ox)/k.sx+.5)*W-.5,v=(.5-(py-oy)/k.sy)*H-.5,a=Math.max(0,Math.min(W-2,Math.floor(u))),b=Math.max(0,Math.min(H-2,Math.floor(v))),p=Math.max(0,Math.min(1,u-a)),q=Math.max(0,Math.min(1,v-b)),i=b*W+a;return(h[i]*(1-p)+h[i+1]*p)*(1-q)+(h[i+W]*(1-p)+h[i+W+1]*p)*q}}}
const tex=async u=>{const t=new T.Texture(await anh(u));t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
function luoi(g){const p=new T.PlaneGeometry(g.k.sx*(1-1/g.W),g.k.sy*(1-1/g.H),g.W-1,g.H-1),a=p.attributes.position;for(let i=0;i<a.count;i++)a.setZ(i,g.h[i]);p.computeVertexNormals();return p}
function dai(L,g,w,mau,len,thu){const p=[];for(let i=0;i<L.length-1;i++){const[a,b]=L[i],[c,d]=L[i+1],n=Math.max(1,Math.ceil(Math.hypot(c-a,d-b)/60));for(let k=0;k<n;k++)p.push([a+(c-a)*k/n,b+(d-b)*k/n])}p.push(L[L.length-1]);const z=p.map(q=>g.z(q[0],q[1])),v=[],ix=[];
 p.forEach((q,i)=>{const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,x=-(b[1]-a[1])/m*w/2,y=(b[0]-a[0])/m*w/2;let s=0,n=0;for(let k=-2;k<=2;k++)if(z[i+k]!=null){s+=z[i+k];n++}s=s/n+len;v.push(q[0]+x,q[1]+y,s,q[0]-x,q[1]-y,s);if(i){const j=i*2;ix.push(j-2,j-1,j,j,j-1,j+1)}});
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(v,3));o.setIndex(ix);const m=new T.Mesh(o,new T.MeshBasicMaterial({color:mau,side:2,depthTest:false,transparent:true}));m.renderOrder=thu;return m}
const giua=(L,t)=>{let s=0;const d=L.slice(1).map((p,i)=>Math.hypot(p[0]-L[i][0],p[1]-L[i][1])),T0=d.reduce((a,b)=>a+b,0)*t;for(let i=0;i<d.length;i++){if(s+d[i]>=T0){const k=(T0-s)/d[i];return[L[i][0]+(L[i+1][0]-L[i][0])*k,L[i][1]+(L[i+1][1]-L[i][1])*k]}s+=d[i]}return L[L.length-1]};
const[gv,tv]=await Promise.all([cao('cao-vung.png',D.vung),tex('nen-vung.webp')]);
const vung=new T.Group(),xa=new T.Group();S.add(vung,xa);
const mv=new T.Mesh(luoi(gv),new T.MeshStandardMaterial({map:tv,roughness:1,transparent:true}));mv.position.set(D.vung.ox,D.vung.oy,0);mv.receiveShadow=mv.castShadow=true;vung.add(mv);
const day=nho()?1.5:1;vung.add(dai(D.ranh,gv,120*day,'#ffffff',45,3),dai(D.lk,gv,250*day,'#faf6ee',48,4),dai(D.lk,gv,125*day,'#2f4034',50,5),dai(D.dl,gv,330*day,'#fffaf0',55,6),dai(D.dl,gv,195*day,'#f26e22',60,7));
S.add(new T.HemisphereLight('#fff8ea','#a8977a',2.4));const su=new T.DirectionalLight('#fff0d4',2.45);su.position.set(D.vung.ox-20000,D.vung.oy+16000,16000);su.target.position.set(D.vung.ox,D.vung.oy,0);su.castShadow=true;su.shadow.mapSize.set(nho()?2048:4096,nho()?2048:4096);su.shadow.bias=-.0004;su.shadow.normalBias=30;S.add(su,su.target);
let gx,mx,TX={},cho;
const duXa=()=>cho||(cho=(async()=>{const[g,mk0,t1,t2]=await Promise.all([cao('cao-xa.png',D.xa),anh('mat-na-xa.png'),tex('nen-xa.webp'),tex('do-doc.webp')]);gx=g;const mk=new T.Texture(mk0);mk.needsUpdate=true;mk.anisotropy=8;TX={xa:t1,doc:t2};
 mx=new T.Mesh(luoi(gx),new T.MeshStandardMaterial({map:t1,alphaMap:mk,alphaTest:.5,roughness:1}));mx.receiveShadow=mx.castShadow=true;xa.add(mx);
 const s=[],bs=-900,L=D.ranh;for(let i=0;i<L.length-1;i++){const[a,b]=L[i],[c,d]=L[i+1],n=Math.ceil(Math.hypot(c-a,d-b)/70);for(let k=0;k<n;k++){const x=a+(c-a)*k/n,y=b+(d-b)*k/n,X=a+(c-a)*(k+1)/n,Y=b+(d-b)*(k+1)/n,p=gx.z(x,y)+4,q=gx.z(X,Y)+4;s.push(x,y,p,x,y,bs,X,Y,q,X,Y,q,x,y,bs,X,Y,bs)}}
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(s,3));o.computeVertexNormals();xa.add(new T.Mesh(o,new T.MeshStandardMaterial({color:'#bb8862',side:2,roughness:1})));xa.add(dai(D.truc,gx,190*day,'#fffaf0',22,5),dai(D.truc,gx,110*day,'#f26e22',24,6))})());
let N=[],xe=null,ban=1,W=1,H=1,goc,dich=null,dau=1;
const them=(h,c,p,g,dy)=>{const e=document.createElement('div');e.className='n '+c;e.innerHTML=h;nh.append(e);N.push({e,p:new T.Vector3(p[0],p[1],g.z(p[0],p[1])+50),d:dy||0})};
const cam={x:0,y:0,z:0,r:66000,a:-.2,e:.92};
function kho(){W=san.clientWidth;H=san.clientHeight;if(!W)return;R.setSize(W,H,false);C.setViewOffset(K.w,K.h,-K.x,-K.y,W,H);ban=1}
const bay=(o,ngay)=>{goc=o;if(ngay||IT){Object.assign(cam,o);dich=null}else dich={tu:{...cam},toi:o,t:performance.now()};ban=1};
async function canh(){const l=lop;if(l!=='noi'){await duXa();if(l!==lop)return}
 bd.dataset.lop=l;vung.visible=l==='noi';xa.visible=!vung.visible;nh.innerHTML='';N=[];xe=null;kho();const d=D.diem,ph=nho();let D0=25000;
 if(vung.visible){them(CH.dl,'to',[d.dalat[0]+900,d.dalat[1]],gv,ph?-24:-34);them(CH.nb,'to sg',[d.namban[0]+(ph?4000:3700),d.namban[1]-(ph?700:300)],gv);them(CH.deo,'',giua(D.dl,.42),gv,-22);them(CH.sb,'',[d.lk[0]+(ph?2600:1200),d.lk[1]],gv,ph?20:27);if(!ph){them(CH.tl,'',[d.tl[0]+3700,d.tl[1]-900],gv);them(CH.k1,'km',[giua(D.dl,.14)[0]-300,giua(D.dl,.14)[1]],gv,26)}xe=document.createElement('div');xe.className='bd-xe';nh.append(xe);bay({x:2700,y:900,z:200,r:66000,a:-.2,e:.92},dau)}
 else{mx.material.map=TX[l];const t=l==='doc'?'':'sg';them(CH.ml,'to '+t,[ph?-4300:-4100,ph?3500:3800],gx);them(CH.dt,'to '+t,[ph?3300:3900,ph?300:600],gx);them(CH.gl,'to '+t,[-3400,-5000],gx);them(CH.tt,t,[d.namban[0]+(ph?2500:1700),d.namban[1]],gx);them(CH.tv,t,[d.thacvoi[0]-(ph?1300:900),d.thacvoi[1]],gx,4);if(!ph)them(CH.tg,t,d.tgm,gx);them(CH.a,'km',D.truc[0],gx,-24);them(CH.b,'km',D.truc[D.truc.length-1],gx,ph?16:24);D0=11500;bay({x:300,y:ph?-300:-900,z:-200,r:ph?43000:42000,a:-.24,e:.8},dau)}
 Object.assign(su.shadow.camera,{left:-D0,right:D0,top:D0,bottom:-D0,near:100,far:80000});su.shadow.camera.updateProjectionMatrix();R.shadowMap.needsUpdate=true;dau=0;ban=1}
let thay=1;new IntersectionObserver(e=>{thay=e[0].isIntersecting;ban=1}).observe(san);
const v3=new T.Vector3(),X=()=>(v3.x+1)/2*W,Y=()=>(1-v3.y)/2*H;
function ve(t){requestAnimationFrame(ve);if(!thay||document.hidden||!san.clientWidth)return;
 if(dich){const k=Math.min(1,(t-dich.t)/1300),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;for(const q in dich.toi)cam[q]=dich.tu[q]+(dich.toi[q]-dich.tu[q])*e;if(k===1)dich=null;ban=1}
 if(ban){const c=Math.cos(cam.e)*cam.r;C.position.set(cam.x+Math.sin(cam.a)*c,cam.y-Math.cos(cam.a)*c,cam.z+Math.sin(cam.e)*cam.r);C.lookAt(cam.x,cam.y,cam.z);C.updateMatrixWorld();R.render(S,C);for(const n of N){v3.copy(n.p).project(C);n.e.style.transform='translate('+X()+'px,'+(Y()+n.d)+'px) translate(-50%,-50%)';n.e.style.visibility=v3.z<1?'':'hidden'}}
 if(xe){const k=IT?.45:Math.min(1,(t%11000)/9000),p=giua(D.dl,k);v3.set(p[0],p[1],gv.z(p[0],p[1])+60).project(C);xe.style.transform='translate('+(X()-8)+'px,'+(Y()-8)+'px)';if(MC&&lop==='noi'){MC.c.setAttribute('cx',MC.x(k*100));MC.c.setAttribute('cy',MC.y(MC.q[Math.min(100,Math.round(k*100))]))}}ban=0}
const ng=new Map();let kc=0;const nghieng=v=>{cam.e=Math.max(.3,Math.min(1.45,v))},zoom=k=>{cam.r=Math.max(14000,Math.min(110000,cam.r*k));ban=1},xong=()=>goi.classList.add('an');
san.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;san.setPointerCapture(e.pointerId);ng.set(e.pointerId,e);dich=null});
san.addEventListener('pointermove',e=>{const o=ng.get(e.pointerId);if(!o)return;ng.set(e.pointerId,e);if(ng.size===1){cam.a-=(e.clientX-o.clientX)*.006;if(e.pointerType==='mouse')nghieng(cam.e+(e.clientY-o.clientY)*.005)}else{const[a,b]=[...ng.values()],k=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);if(kc)zoom(kc/k);kc=k}ban=1;xong()});
for(const k of['pointerup','pointercancel'])san.addEventListener(k,e=>{ng.delete(e.pointerId);kc=0});
san.addEventListener('wheel',e=>{if(e.ctrlKey||e.metaKey){e.preventDefault();dich=null;zoom(Math.exp(e.deltaY*.004))}},{passive:false});
san.addEventListener('keydown',e=>{if(e.target!==san)return;const k={ArrowLeft:()=>cam.a+=.12,ArrowRight:()=>cam.a-=.12,ArrowUp:()=>nghieng(cam.e+.08),ArrowDown:()=>nghieng(cam.e-.08),'+':()=>zoom(.85),'=':()=>zoom(.85),'-':()=>zoom(1.18)}[e.key];if(k){e.preventDefault();dich=null;k();ban=1;xong()}});
const nut=bd.querySelectorAll('.bd-zm button');nut[0].onclick=()=>{dich=null;zoom(.75)};nut[1].onclick=()=>{dich=null;zoom(1.33)};nut[2].onclick=()=>goc&&bay(goc);
new ResizeObserver(()=>{khung();kho()}).observe(san);
B3=()=>canh();await canh();requestAnimationFrame(ve);
requestAnimationFrame(()=>requestAnimationFrame(()=>{bd.classList.add('co3d');if(goi.tagName==='BUTTON'){const s=document.createElement('span');s.className='bd-goi';goi.replaceWith(s);goi=s}goi.textContent=CH.keo;setTimeout(xong,6000)}));
}
})();
