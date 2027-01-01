/* Phần 3D của bản đồ Nam Ban: chỉ được gọi từ ban-do-3d.js khi bấm "Xoay 3D". */
let may=null;const G='/data/ban-do/',V='?v=4';
export async function bat(bd,TT){if(!may)may=await dung(bd,TT);await may.mo()}
async function dung(bd,TT){
const san=bd.querySelector('.bd-san'),nh=bd.querySelector('.bd-nh'),K=TT.khung,nho=TT.nho,IT=TT.IT,EN=TT.EN;
const[D,T]=await Promise.all([fetch(G+'ban-do.json'+V).then(r=>r.json()),import(G+'three-r170.module.min.js')]);
const VG={...D.cu,...D.canh},R=new T.WebGLRenderer({antialias:true,alpha:true});R.setPixelRatio(Math.min(devicePixelRatio,2));R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.shadowMap.autoUpdate=false;san.insertBefore(R.domElement,nh);
const S=new T.Scene(),C=new T.PerspectiveCamera(24,4/3,100,300000);C.up.set(0,0,1);const EX=1.9,Z0=800;
const anh=u=>new Promise((o,x)=>{const i=new Image();i.onload=()=>o(i);i.onerror=x;i.src=G+u});
async function cao(u,k){const i=await anh(u),c=document.createElement('canvas');c.width=i.width;c.height=i.height;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);const a=x.getImageData(0,0,i.width,i.height).data,h=new Float32Array(i.width*i.height);for(let j=0;j<h.length;j++)h[j]=((a[j*4]*256+a[j*4+1])/10-Z0)*EX;const W=i.width,H=i.height,ox=k.ox||0,oy=k.oy||0;
 return{h,W,H,k,z(px,py){const u=((px-ox)/k.sx+.5)*W-.5,v=(.5-(py-oy)/k.sy)*H-.5,a=Math.max(0,Math.min(W-2,Math.floor(u))),b=Math.max(0,Math.min(H-2,Math.floor(v))),p=Math.max(0,Math.min(1,u-a)),q=Math.max(0,Math.min(1,v-b)),i=b*W+a;return(h[i]*(1-p)+h[i+1]*p)*(1-q)+(h[i+W]*(1-p)+h[i+W+1]*p)*q}}}
const tex=async u=>{const t=new T.Texture(await anh(u));t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
function luoi(g){const p=new T.PlaneGeometry(g.k.sx*(1-1/g.W),g.k.sy*(1-1/g.H),g.W-1,g.H-1),a=p.attributes.position;for(let i=0;i<a.count;i++)a.setZ(i,g.h[i]);p.computeVertexNormals();return p}
function dai(L,g,w,mau,len,thu){const p=[];for(let i=0;i<L.length-1;i++){const[a,b]=L[i],[c,d]=L[i+1],n=Math.max(1,Math.ceil(Math.hypot(c-a,d-b)/60));for(let k=0;k<n;k++)p.push([a+(c-a)*k/n,b+(d-b)*k/n])}p.push(L[L.length-1]);const z=p.map(q=>g.z(q[0],q[1])),v=[],ix=[];
 p.forEach((q,i)=>{const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,x=-(b[1]-a[1])/m*w/2,y=(b[0]-a[0])/m*w/2;let s=0,n=0;for(let k=-2;k<=2;k++)if(z[i+k]!=null){s+=z[i+k];n++}s=s/n+len;v.push(q[0]+x,q[1]+y,s,q[0]-x,q[1]-y,s);if(i){const j=i*2;ix.push(j-2,j-1,j,j,j-1,j+1)}});
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(v,3));o.setIndex(ix);const m=new T.Mesh(o,new T.MeshBasicMaterial({color:mau,side:2,depthTest:false,transparent:true}));m.renderOrder=thu;return m}
const day=nho()?1.5:1,vung=new T.Group(),xa=new T.Group();S.add(vung,xa);vung.visible=xa.visible=false;
S.add(new T.HemisphereLight('#fff8ea','#a8977a',2.4));const su=new T.DirectionalLight('#fff0d4',2.45);su.castShadow=true;su.shadow.mapSize.set(nho()?2048:4096,nho()?2048:4096);su.shadow.bias=-.0004;su.shadow.normalBias=30;S.add(su,su.target);
let gv,mv,gx,mx,mn,TX={},TN={},c1,c2,gn2;const vien={},MAU={'me-linh':'#5f7f5a','trung-tam':'#d08a55','dong-thanh':'#d9c98f','gia-lam':'#86a3a0'};
const taiVung=()=>c1||(c1=(async()=>{const[g,t]=await Promise.all([cao('cao-vung.png',D.vung),tex('nen-vung.webp')]);gv=g;mv=new T.Mesh(luoi(g),new T.MeshStandardMaterial({map:t,roughness:1,transparent:true}));mv.position.set(D.vung.ox,D.vung.oy,0);mv.receiveShadow=mv.castShadow=true;vung.add(mv,dai(D.ranh,g,120*day,'#ffffff',45,3),dai(D.canh['nam-ha'],g,60*day,'#fffaf0',44,3),dai(D.ct,g,150*day,'#f6efdf',46,3),dai(D.ct,g,75*day,'#85745a',47,4),dai(D.lk,g,250*day,'#faf6ee',48,4),dai(D.lk,g,125*day,'#2f4034',50,5),dai(D.dl,g,330*day,'#fffaf0',55,6),dai(D.dl,g,195*day,'#f26e22',60,7))})());
const taiXa=()=>c2||(c2=(async()=>{const[g,mk0,t1,t2,gn,n1,n2]=await Promise.all([cao('cao-xa.png',D.xa),anh('mat-na-xa.png'+V),tex('nen-xa.webp'),tex('do-cao.webp'),cao('cao-nh.png'+V,D.nh),tex('nen-nh.webp'+V),tex('docao-nh.webp'+V)]);gx=g;const mk=new T.Texture(mk0);mk.needsUpdate=true;mk.anisotropy=8;TX={ranh:t1,cao:t2};TN={ranh:n1,cao:n2};
 mx=new T.Mesh(luoi(g),new T.MeshStandardMaterial({map:t1,alphaMap:mk,alphaTest:.5,roughness:1}));mx.receiveShadow=mx.castShadow=true;mn=new T.Mesh(luoi(gn),new T.MeshStandardMaterial({map:n1,alphaTest:.5,roughness:1}));mn.position.set(D.nh.ox,D.nh.oy,0);mn.receiveShadow=mn.castShadow=true;xa.add(mx,mn);
 const bs=-900;for(const[L,g_,mau]of[[D.ranh,g,'#bb8862'],[D.canh['nam-ha'],gn,'#cdb692']]){const s=[];for(let i=0;i<L.length-1;i++){const[a,b]=L[i],[c,d]=L[i+1],n=Math.ceil(Math.hypot(c-a,d-b)/70);for(let k=0;k<n;k++){const x=a+(c-a)*k/n,y=b+(d-b)*k/n,X=a+(c-a)*(k+1)/n,Y=b+(d-b)*(k+1)/n,p=g_.z(x,y)+4,q=g_.z(X,Y)+4;s.push(x,y,p,x,y,bs,X,Y,q,X,Y,q,x,y,bs,X,Y,bs)}}
 const o=new T.BufferGeometry();o.setAttribute('position',new T.Float32BufferAttribute(s,3));o.computeVertexNormals();xa.add(new T.Mesh(o,new T.MeshStandardMaterial({color:mau,side:2,roughness:1})))}
 for(const l of D.trong)xa.add(dai(l,g,60*day,'#fffaf0',20,3));for(const k in D.cu){vien[k]=dai(D.cu[k],g,70*day,'#f26e22',26,4);xa.add(vien[k])}vien['nam-ha']=dai(D.canh['nam-ha'],gn,70*day,'#f26e22',26,4);xa.add(vien['nam-ha']);gn2=gn})());
let N=[],W=1,H=1,ban=1,goc,dich=null,dau=1,chay=0;const cam={x:2700,y:900,z:200,r:66000,a:-.2,e:.92};
const kho=()=>{W=san.clientWidth;H=san.clientHeight;if(!W)return;R.setSize(W,H,false);C.setViewOffset(K.w,K.h,-K.x,-K.y,W,H);ban=1};
const bay=o=>{goc=o;if(dau||IT){Object.assign(cam,o);dich=null}else dich={tu:{...cam},toi:o,t:performance.now()};dau=0;ban=1};
/* nhãn lấy lại đúng chữ đang có trên bản tĩnh */
const them=(e0,p,g)=>{const e=e0.cloneNode(true);e.hidden=false;e.removeAttribute('style');if(e.classList.contains('moc'))e.lastChild.className=e.dataset.moc==='linh-an'?'t':'p';nh.append(e);N.push({e,p:new T.Vector3(p[0],p[1],g.z(p[0],p[1])+50)})};
let lopCu='';
async function canh(){const l=TT.lop,noi=l==='noi';await(noi?taiVung():taiXa());if(l!==TT.lop)return;vung.visible=noi;xa.visible=!noi;nh.innerHTML='';N=[];if(lopCu!==''&&(lopCu==='noi')!==noi)dau=1;lopCu=l;kho();const E=q=>bd.querySelectorAll('.bd-anh '+q),g=noi?gv:gx;
 for(const e of E(noi?'.bd-noi .n[data-p]':'.bd-xa .n[data-p]')){if(TT.vc?e.dataset.v!==TT.vc:e.dataset.v)continue;them(e,e.dataset.p.split(',').map(Number),e.classList.contains('ke')?gn2:g)}
 const D0=noi?25000:14500,ox=noi?D.vung.ox:0,oy=noi?D.vung.oy:0;su.position.set(ox-20000,oy+16000,16000);su.target.position.set(ox,oy,0);Object.assign(su.shadow.camera,{left:-D0,right:D0,top:D0,bottom:-D0,near:100,far:80000});su.shadow.camera.updateProjectionMatrix();R.shadowMap.needsUpdate=true;
 if(noi)return bay({x:2700,y:900,z:200,r:66000,a:-.2,e:.92});
 mx.material.map=TX[l];mn.material.map=TN[l];for(const k in vien)vien[k].visible=k===TT.vc;
 if(!TT.vc)return bay({x:-1900,y:-1500,z:-200,r:39500,a:-.2,e:.95});
 let a=[1e9,1e9],b=[-1e9,-1e9];for(const p of VG[TT.vc])for(const i of[0,1]){a[i]=Math.min(a[i],p[i]);b[i]=Math.max(b[i],p[i])}const x=(a[0]+b[0])/2,y=(a[1]+b[1])/2;bay({x,y:y-(b[1]-a[1])*.05,z:(TT.vc==='nam-ha'?gn2:gx).z(x,y)*.6,r:Math.max((b[0]-a[0])*2.3,(b[1]-a[1])*2.7),a:-.12,e:.95})}
const v3=new T.Vector3();
/* chữ địa danh 3D: dừng tay thì xếp lại, thử phải, trái, trên, dưới; hết chỗ thì chỉ để chấm */
let hen=0;const xep=()=>{const M=N.filter(n=>n.e.classList.contains('moc')&&n.x!==undefined&&n.e.offsetWidth+n.e.offsetHeight+n.e.getClientRects().length>0&&getComputedStyle(n.e).display!=='none').map(n=>({n,c:n.e.lastChild,w:n.e.lastChild.offsetWidth,h:n.e.lastChild.offsetHeight})),R=M.map(m=>[m.n.x-7,m.n.y-7,m.n.x+7,m.n.y+7,m]),de=(a,b)=>a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3];
 M.sort((a,b)=>(b.n.e.dataset.moc===TT.mc)-(a.n.e.dataset.moc===TT.mc));
 for(const m of M){let ok='an';for(const[k,x,y]of[['p',11,-m.h/2],['t',-11-m.w,-m.h/2],['l',-m.w/2,-10-m.h],['x',-m.w/2,10]]){const r=[m.n.x+x-3,m.n.y+y-1,m.n.x+x+m.w+3,m.n.y+y+m.h+1];if(r[0]<4||r[2]>W-4||R.some(q=>q[4]!==m&&de(r,q)))continue;R.push(r);ok=k;break}m.c.className=ok}};
function ve(t){if(!chay)return;requestAnimationFrame(ve);if(document.hidden||!san.clientWidth)return;
 if(dich){const k=Math.min(1,(t-dich.t)/1000),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;for(const q in dich.toi)cam[q]=dich.tu[q]+(dich.toi[q]-dich.tu[q])*e;if(k===1)dich=null;ban=1}
 if(ban){ban=0;const c=Math.cos(cam.e)*cam.r;C.position.set(cam.x+Math.sin(cam.a)*c,cam.y-Math.cos(cam.a)*c,cam.z+Math.sin(cam.e)*cam.r);C.lookAt(cam.x,cam.y,cam.z);C.updateMatrixWorld();R.render(S,C);for(const n of N){v3.copy(n.p).project(C);n.x=(v3.x+1)/2*W;n.y=(1-v3.y)/2*H;n.e.style.transform='translate('+(v3.x+1)/2*W+'px,'+(1-v3.y)/2*H+'px)'+(n.e.classList.contains('moc')?'':' translate(-50%,-50%)')}clearTimeout(hen);hen=setTimeout(xep,90)}}
const tia=new T.Raycaster(),trong=(L,x,y)=>{let c=false;for(let i=0,j=L.length-1;i<L.length;j=i++){const a=L[i],b=L[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
function bam(e){const r=san.getBoundingClientRect();tia.setFromCamera(new T.Vector2((e.clientX-r.left)/W*2-1,1-(e.clientY-r.top)/H*2),C);const h=tia.intersectObjects(vung.visible?[mv]:[mx,mn])[0];if(!h)return;for(const k in VG)if(trong(VG[k],h.point.x,h.point.y)){if(TT.lop==='noi'&&k!=='nam-ha')TT.lopMoi('ranh');else if(k!==TT.vc)TT.vung(k);return}}
const ng=new Map(),bat3=()=>bd.classList.contains('co3d');let kc=0,ha=null;const nghieng=v=>{cam.e=Math.max(.3,Math.min(1.45,v))},zoom=k=>{cam.r=Math.max(9000,Math.min(110000,cam.r*k));ban=1};
san.addEventListener('pointerdown',e=>{if(!bat3()||e.target.closest('button'))return;san.setPointerCapture(e.pointerId);ng.set(e.pointerId,e);ha=ng.size===1?{x:e.clientX,y:e.clientY,t:e.timeStamp}:null;dich=null});
san.addEventListener('pointermove',e=>{const o=ng.get(e.pointerId);if(!o)return;ng.set(e.pointerId,e);if(ng.size===1){cam.a-=(e.clientX-o.clientX)*.006;if(e.pointerType==='mouse')nghieng(cam.e+(e.clientY-o.clientY)*.005)}else{const[a,b]=[...ng.values()],k=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);if(kc)zoom(kc/k);kc=k}ban=1});
for(const k of['pointerup','pointercancel'])san.addEventListener(k,e=>{ng.delete(e.pointerId);kc=0;const h=ha;ha=null;if(k==='pointerup'&&h&&Math.hypot(e.clientX-h.x,e.clientY-h.y)<8&&e.timeStamp-h.t<600)bam(e)});
san.addEventListener('wheel',e=>{if(bat3()&&(e.ctrlKey||e.metaKey)){e.preventDefault();dich=null;zoom(Math.exp(e.deltaY*.004))}},{passive:false});
san.addEventListener('keydown',e=>{if(!bat3()||e.target!==san)return;const k={ArrowLeft:()=>cam.a+=.12,ArrowRight:()=>cam.a-=.12,ArrowUp:()=>nghieng(cam.e+.08),ArrowDown:()=>nghieng(cam.e-.08),'+':()=>zoom(.85),'=':()=>zoom(.85),'-':()=>zoom(1.18)}[e.key];if(k){e.preventDefault();dich=null;k();ban=1}});
new ResizeObserver(kho).observe(san);
return{async mo(){dau=1;TT.doi=()=>canh().catch(e=>console.warn('ban-do-3d',e));TT.dung=()=>{chay=0;TT.doi=null};await canh();chay=1;ban=1;requestAnimationFrame(ve)}};
}
