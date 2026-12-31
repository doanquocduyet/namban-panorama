/* Lớp "Nắng" của bản đồ Nam Ban (/ban-do-nam-ban, /en/nam-ban-map): chỉ được gọi từ ban-do-3d.js khi bấm nút "Nắng".
   Tính bằng độ cao thật (Copernicus 30 m) và vị trí mặt trời thật. Bóng quét một lượt trên lưới độ cao (mỗi ô nhìn ngược về phía
   mặt trời), nên kéo thanh giờ là chạy ngay, không cần máy chủ. */
const G='/data/ban-do/',V='?v=4',rad=Math.PI/180,LAT=11.8406,LON=108.3356;
const VI={gio:'Theo giờ',ca:'Cả ngày',bac:'Bắc',dong:'Đông',nam:'Nam',tay:'Tây',toi:'Nắng tới',khuat:'Nắng khuất',co:'Có nắng',nd:'Nhìn ra đông',nt:'Nhìn ra tây',cao:h=>'cao khoảng '+h.toLocaleString('vi-VN')+' m',
 luu:'Tính cho trời quang, theo địa hình. Chưa tính mây, nhà và cây. Giờ làm tròn 5\u00a0phút.',don:'có thể đón nắng trong ngày',thang:m=>'Tháng\u00a0'+m,ngay:(n,m)=>n+' tháng '+m,g:x=>x+' giờ',dai:(h,p)=>h+' giờ'+(p?' '+p:''),chay:'Chạy cả ngày',dung:'Dừng',diem:'Điểm vừa chọn',
 chua:'mặt trời chưa lên',lan:'mặt trời đã lặn',nang:'đang có nắng',bong:'đang trong bóng đồi',sang:p=>p?'Sáng: đồi phía đông che khoảng '+p+'\u00a0phút.':'Sáng: gần như không bị che.',chieu:p=>p?'Chiều: đồi phía tây che khoảng '+p+'\u00a0phút.':'Chiều: gần như không bị che.',
 trua:(d,b)=>'Giữa trưa: mặt trời '+(d<4?'gần đứng\u00a0bóng.':'nghiêng về '+(b?'bắc':'nam')+' '+d+'°.'),cuoi:(l,b)=>'Cuối ngày: nắng từ '+(l<8?'gần chính tây.':'hướng tây, lệch '+(b?'bắc':'nam')+' '+l+'°.'),san:'Bản đồ 3D nắng ở Nam Ban, kéo để xoay, chạm để chọn điểm',lg:'Giờ trong ngày',ln:'Ngày trong năm'};
const EN={gio:'By hour',ca:'Whole day',bac:'North',dong:'East',nam:'South',tay:'West',toi:'First sun',khuat:'Last sun',co:'Sunlit',nd:'Looking east',nt:'Looking west',cao:h=>'about '+h.toLocaleString('en-US')+' m',
 luu:'Clear sky, terrain only. Clouds, houses and trees are not included. Times rounded to 5\u00a0minutes.',don:'of possible sun in the day',thang:m=>['Mar','Jun','Sep','Dec'][m/3-1],ngay:(n,m)=>n+' '+['January','February','March','April','May','June','July','August','September','October','November','December'][m-1],g:x=>x.replace(',','.')+' h',dai:(h,p)=>h+' h'+(p?' '+p:''),chay:'Play the day',dung:'Pause',diem:'Selected point',
 chua:'before sunrise',lan:'after sunset',nang:'in the sun',bong:'in hill shade',sang:p=>p?'Morning: hills to the east block it for about '+p+'\u00a0min.':'Morning: almost nothing in the way.',chieu:p=>p?'Afternoon: hills to the west block it for about '+p+'\u00a0min.':'Afternoon: almost nothing in the way.',
 trua:(d,b)=>'Midday: sun '+(d<4?'almost overhead.':'leans '+d+'° to the '+(b?'north.':'south.')),cuoi:(l,b)=>'Late day: sun from '+(l<8?'almost due west.':l+'° '+(b?'north':'south')+' of due west.'),san:'3D sun map of Nam Ban, drag to rotate, tap to pick a point',lg:'Time of day',ln:'Day of year'};
let may=null;export const bat=(bd,A)=>may||(may=dung0(bd,A).catch(e=>{may=null;throw e}));
async function dung0(bd,A){
const t=A.EN?EN:VI,IT=A.IT,nho=A.nho,$=q=>bd.querySelector(q),$$=q=>[...bd.querySelectorAll(q)],TT={ngay:355,phut:960,che:'gio',diem:null},mo=()=>bd.dataset.lop==='nang';
/* ---------- khung ---------- */
await new Promise((o,x)=>{const l=document.createElement('link');l.rel='stylesheet';l.href='/ban-do-nang.css?v=1';l.onload=o;l.onerror=x;document.head.append(l)});
const nut0=['nha-trang','ho-dong-thanh','cho-thang-long','doi-che-me-linh','ho-bai-cong','thac-voi'].map(m=>{const e=$('.bd-anh [data-moc="'+m+'"]');return e?'<button type="button" data-d="'+e.dataset.p+'" aria-pressed="false">'+e.querySelector('span').textContent+'</button>':''}).join('');
const ten=$$('.bd-xa .ten').map(e=>'<span class="nn" data-p="'+e.dataset.p+'">'+e.firstChild.textContent+'</span>').join('');
const o0=(k,b,l,r)=>'<figure class="h-'+k+'"><svg viewBox="0 0 160 84" aria-hidden="true"><path class="duong"/><circle class="mt" r="5.5"/><path class="doi"/></svg><figcaption><b>'+b+'</b><span>'+l+'</span><span>'+r+'</span></figcaption></figure>',nho1=x=>x.toLowerCase();
const h0=(s)=>{const d=document.createElement('div');d.innerHTML=s;return[...d.children]};
$('.bd-p[data-l=nang]').append(...h0('<div class="nx-noi">'+nut0+'</div><div class="t-dau"><b class="t-ten"></b><span class="t-cao"></span></div><div class="t-so"><div><span>'+t.toi+'</span><b class="t-toi"></b></div><div><span>'+t.khuat+'</span><b class="t-khuat"></b></div><div><span>'+t.co+'</span><b class="t-co"></b></div></div><p class="t-cau" aria-live="polite"></p><div class="t-nhin">'+o0('d',t.nd,nho1(t.bac),nho1(t.nam))+o0('t',t.nt,nho1(t.nam),nho1(t.bac))+'</div><p class="t-huong"></p><p class="t-luu">'+t.luu+'</p>'));
$('.bd-san').after(...h0('<div class="nx-san" role="group" aria-label="'+t.san+'"><svg class="nx-vom" aria-hidden="true"><path class="vg"/><path class="ch"/><path class="cd"/><path class="cx"/><path class="tia"/></svg><div class="nx-nh" aria-hidden="true">'+ten+'<span class="hh" data-az="0">'+t.bac+'</span><span class="hh" data-az="90">'+t.dong+'</span><span class="hh" data-az="180">'+t.nam+'</span><span class="hh" data-az="270">'+t.tay+'</span><i class="nx-ghim" hidden></i><i class="nx-mt"></i></div><div class="nx-che"><button type="button" data-c="gio" aria-pressed="true">'+t.gio+'</button><button type="button" data-c="ca" aria-pressed="false">'+t.ca+'</button></div></div>'));
$('.bd-lop').after(...h0('<div class="nx-dk"><div class="d-gio"><div class="d-t"><button type="button" class="nx-chay" aria-label="'+t.chay+'" aria-pressed="false"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="p1" d="M8 5.5v13l11-6.5z"/><path class="p2" d="M9 7v10M15 7v10"/></svg></button><b class="g-gio"></b><span class="g-tt"></span></div><input type="range" id="gio" aria-label="'+t.lg+'" min="300" max="1140" step="5" value="960"></div><div class="d-ca"><div><span class="cg-lo"></span><i></i><span class="cg-hi"></span></div><em>'+t.don+'</em></div><div class="d-ngay"><div class="d-t"><b class="g-ngay"></b><span class="nx-mua">'+[[80,3],[172,6],[266,9],[355,12]].map(x=>'<button type="button" data-n="'+x[0]+'">'+t.thang(x[1])+'</button>').join('')+'</span></div><input type="range" id="ngay" aria-label="'+t.ln+'" min="1" max="365" step="1" value="355"></div></div>'));
const san=$('.nx-san');

/* ---------- mặt trời (công thức NOAA) ---------- */
function troi(n,ph){ // n: ngày trong năm 1..365, ph: phút giờ Việt Nam
 const d=(Date.UTC(2027,0,n)+(ph-420)*6e4)/864e5+2440587.5-2451545,T=d/36525,L=(280.46646+T*(36000.76983+T*.0003032))%360,M=(357.52911+T*35999.05029)*rad,e=.016708634-T*.000042037;
 const c=Math.sin(M)*(1.914602-T*.004817)+Math.sin(2*M)*.019993+Math.sin(3*M)*.000289,o=(125.04-1934.136*T)*rad,lam=(L+c-.00569-.00478*Math.sin(o))*rad,ep=(23.439291-T*.0130042+.00256*Math.cos(o))*rad;
 const de=Math.asin(Math.sin(ep)*Math.sin(lam)),y=Math.tan(ep/2)**2,l=L*rad,eq=4/rad*(y*Math.sin(2*l)-2*e*Math.sin(M)+4*e*y*Math.sin(M)*Math.cos(2*l)-.5*y*y*Math.sin(4*l)-1.25*e*e*Math.sin(2*M));
 const h=((ph+eq+4*LON-420)/4-180)*rad,f=LAT*rad,s=Math.sin(f)*Math.sin(de)+Math.cos(f)*Math.cos(de)*Math.cos(h);let a=Math.asin(s)/rad;
 const az=(Math.atan2(Math.sin(h),Math.cos(h)*Math.sin(f)-Math.tan(de)*Math.cos(f))/rad+180+360)%360;
 if(a>-1)a+=1.02/Math.tan((a+10.3/(a+5.11))*rad)/60;return{a,az}} // đã cộng khúc xạ
const gio=p=>Math.floor(p/60)+':'+String(Math.round(p%60)).padStart(2,'0'),tron=p=>Math.round(p/5)*5;
const NG=['',31,28,31,30,31,30,31,31,30,31,30,31];
function lich(n){let m=1;while(n>NG[m]){n-=NG[m];m++}return[n,m]}
/* ---------- độ cao ---------- */
const anh=u=>new Promise((o,x)=>{const i=new Image();i.onload=()=>o(i);i.onerror=x;i.src=G+u});
async function cao(u,k){const i=await anh(u),c=document.createElement('canvas'),W=c.width=i.width,H=c.height=i.height,x=c.getContext('2d',{willReadFrequently:true});x.drawImage(i,0,0);const a=x.getImageData(0,0,W,H).data,h=new Float32Array(W*H);for(let j=0;j<h.length;j++)h[j]=(a[j*4]*256+a[j*4+1])/10;
 const ox=k.ox||0,oy=k.oy||0,g={h,W,H,sx:k.sx,sy:k.sy,cx:k.sx/W,cy:k.sy/H,S:new Float32Array(W*H),
  uv:(x,y)=>[((x-ox)/k.sx+.5)*W-.5,(.5-(y-oy)/k.sy)*H-.5],
  xy:(i,j)=>[((i+.5)/W-.5)*k.sx+ox,(.5-(j+.5)/H)*k.sy+oy],
  lay(A,x,y){const[u,v]=g.uv(x,y),a=Math.max(0,Math.min(W-2,Math.floor(u))),b=Math.max(0,Math.min(H-2,Math.floor(v))),p=Math.max(0,Math.min(1,u-a)),q=Math.max(0,Math.min(1,v-b)),i=b*W+a;return(A[i]*(1-p)+A[i+1]*p)*(1-q)+(A[i+W]*(1-p)+A[i+W+1]*p)*q},
  trong(x,y){const[u,v]=g.uv(x,y);return u>=0&&v>=0&&u<=W-1&&v<=H-1}};return g}

/* quét bóng: S = độ cao mà dưới đó là trong bóng. g2 = lưới rộng hơn, cho bóng của núi ngoài khung */
function quet(g,a,az,g2,ra){const{h,W,H,S,cx,cy}=g,dx=Math.sin(az*rad),dy=-Math.cos(az*rad),tg=Math.tan(Math.max(a,.05)*rad),ngang=Math.abs(dx)/cx>Math.abs(dy)/cy;
 const n1=ngang?W:H,n2=ngang?H:W,s1=ngang?1:W,s2=ngang?W:1,d1=ngang?dx/cx:dy/cy,d2=ngang?dy/cy:dx/cx,buoc=d1>0?-1:1,le=d2/Math.abs(d1),rot=tg/Math.abs(d1);
 for(let q=0,i=d1>0?n1-1:0;q<n1;q++,i+=buoc){const ip=i-buoc;for(let j=0;j<n2;j++){const k=i*s1+j*s2,v=j+le,b=Math.floor(v);let s=-1e4;
   if(q&&b>=0&&b<n2-1){const f=v-b,m=ip*s1+b*s2;s=S[m]*(1-f)+S[m+s2]*f-rot}
   else if(g2){const p=g.xy(ngang?i:j,ngang?j:i),t=g2.lay(g2.S,p[0],p[1]);s=t>h[k]+12?t:-1e4}
   if(ra){let t=(h[k]-s+5)/10;t=t<0?0:t>1?1:t;ra[k]=t*255}
   S[k]=s>h[k]?s:h[k]}}}

const[T,D]=await Promise.all([import(G+'three-r170.module.min.js'),fetch(G+'ban-do.json'+V).then(r=>r.json())]);
const[gx,gv,i1,i2,i3]=await Promise.all([cao('cao-xa.png',D.xa),cao('cao-vung.png',D.vung),anh('nen-xa.webp'),anh('do-cao.webp'),anh('mat-na-xa.png'+V)]);
const N=gx.W*gx.H,EX=1.9,Z0=900,cz=(x,y)=>(gx.lay(gx.h,x,y)-Z0)*EX;

/* ---------- cảnh ---------- */
const R=new T.WebGLRenderer({antialias:true,alpha:true});R.setPixelRatio(Math.min(devicePixelRatio,2));san.insertBefore(R.domElement,san.firstChild);
const S=new T.Scene(),C=new T.PerspectiveCamera(24,1,500,200000);C.up.set(0,0,1);
const tx=(i,mau)=>{const t=new T.Texture(i);if(mau)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.needsUpdate=true;return t};
const bong=new Uint8Array(N).fill(255),tb=new T.DataTexture(bong,gx.W,gx.H,T.RedFormat,T.UnsignedByteType);
const cd=new Uint8Array(N),tc=new T.DataTexture(cd,gx.W,gx.H,T.RedFormat,T.UnsignedByteType);
const pt=new Uint8Array(N*4);for(let j=0;j<gx.H;j++)for(let i=0;i<gx.W;i++){const h=gx.h,W=gx.W,a=Math.max(0,i-1),b=Math.min(W-1,i+1),c=Math.max(0,j-1),d=Math.min(gx.H-1,j+1),nx=-(h[j*W+b]-h[j*W+a])/((b-a)*gx.cx)*1.5,ny=(h[d*W+i]-h[c*W+i])/((d-c)*gx.cy)*1.5,l=Math.hypot(nx,ny,1),k=(j*W+i)*4;pt[k]=(nx/l*.5+.5)*255;pt[k+1]=(ny/l*.5+.5)*255;pt[k+2]=(1/l*.5+.5)*255;pt[k+3]=255}
const tn=new T.DataTexture(pt,gx.W,gx.H,T.RGBAFormat);for(const t of[tb,tc,tn]){t.minFilter=t.magFilter=T.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true}
const U={nen:{value:tx(i1,1)},doc:{value:tx(i2,1)},mk:{value:tx(i3)},bong:{value:tb},cd:{value:tc},pt:{value:tn},mt:{value:new T.Vector3(0,0,1)},a:{value:40},cn:{value:0}};
const geo=new T.PlaneGeometry(gx.sx*(1-1/gx.W),gx.sy*(1-1/gx.H),gx.W-1,gx.H-1);{const p=geo.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,(gx.h[i]-Z0)*EX)}geo.computeBoundingSphere();
const dat=new T.Mesh(geo,new T.ShaderMaterial({uniforms:U,transparent:true,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`
varying vec2 u;uniform sampler2D nen,doc,mk,bong,cd,pt;uniform vec3 mt;uniform float a,cn;
void main(){vec2 w=vec2(u.x,1.-u.y);vec3 n=normalize(texture2D(pt,w).xyz*2.-1.),d=texture2D(doc,u).rgb,s=texture2D(nen,u).rgb;float m=texture2D(mk,u).r,g=dot(s,vec3(.3,.6,.1));
 vec3 b=mix(vec3(.66,.64,.50),d,.5);b*=.66+.62*g;b=mix(mix(b,vec3(.80,.76,.67),.62),b,m);
 float nuoc=smoothstep(.03,.12,s.b-s.r);b=mix(b,vec3(.30,.44,.50),nuoc*.8);
 float sa=max(sin(radians(a)),0.),thap=1.-smoothstep(3.,28.,a),ngay=smoothstep(-5.,5.,a),nl=max(dot(n,mt),0.);
 vec3 mat=mix(vec3(1.,.94,.80),vec3(1.,.62,.32),thap),vom=mix(vec3(.50,.58,.60),vec3(.30,.37,.50),thap);
 float sang=texture2D(bong,w).r*smoothstep(-.6,.6,a)*pow(nl/max(sa,.20),.75);
 vec3 c=b*(vom*(.50+.38*n.z)*mix(.42,1.,ngay)+mat*min(sang,1.35)*mix(.80,.98,thap));
 float t=texture2D(cd,w).r;vec3 q=t<.5?mix(vec3(.10,.17,.15),vec3(.52,.46,.33),t*2.):mix(vec3(.52,.46,.33),vec3(.98,.76,.42),t*2.-1.);q=mix(q,vec3(.30,.44,.50),nuoc*.6);
 float ds=.62+.5*max(dot(n,normalize(vec3(-.5,.5,.8))),0.);c=mix(c,mix(q*1.15,q*.8+.18,(1.-m)*.7)*ds,cn);
 vec2 e=min(u,1.-u);float al=smoothstep(0.,.13,e.x)*smoothstep(0.,.13,e.y);
 gl_FragColor=vec4(c,al);
 #include <colorspace_fragment>
}`}));S.add(dat);
function dai(L,w,mau,o,thu){const p=[];for(let i=0;i<L.length-1;i++){const[a,b]=L[i],[c,d]=L[i+1],n=Math.max(1,Math.ceil(Math.hypot(c-a,d-b)/60));for(let k=0;k<n;k++)p.push([a+(c-a)*k/n,b+(d-b)*k/n])}p.push(L[L.length-1]);const v=[],ix=[];
 p.forEach((q,i)=>{const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)],m=Math.hypot(b[0]-a[0],b[1]-a[1])||1,x=-(b[1]-a[1])/m*w/2,y=(b[0]-a[0])/m*w/2,z=cz(q[0],q[1])+25;v.push(q[0]+x,q[1]+y,z,q[0]-x,q[1]-y,z);if(i){const j=i*2;ix.push(j-2,j-1,j,j,j-1,j+1)}});
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);const h=new T.Mesh(g,new T.MeshBasicMaterial({color:mau,side:2,transparent:true,opacity:o,depthTest:false}));h.renderOrder=thu;S.add(h)}
for(const l of D.trong)dai(l,nho()?70:42,'#fffaf0',.55,2);dai(D.ranh,nho()?130:85,'#fffaf0',.95,3);

/* ---------- vòm trời: đường mặt trời đi, vẽ bằng SVG phủ lên ---------- */
const TAM=[-200,-500,0],RV=8300,v3=new T.Vector3(),huongv=(a,az)=>[Math.cos(a*rad)*Math.sin(az*rad),Math.cos(a*rad)*Math.cos(az*rad),Math.sin(a*rad)];
let W=1,H=1,ban=1,L=0,K=0;const chieu=p=>{v3.set(p[0],p[1],p[2]).project(C);return[(v3.x+1)/2*W,(1-v3.y)/2*H]};
const tren=(a,az)=>{const d=huongv(a,az);return[TAM[0]+d[0]*RV,TAM[1]+d[1]*RV,TAM[2]+d[2]*RV]};
const cung=n=>{const o=[];for(let p=300;p<=1140;p+=10){const s=troi(n,p);if(s.a>=-.3)o.push(tren(s.a,s.az))}return o};
let C0=[],CH=cung(355),CD=cung(172);const net=L=>L.length?'M'+L.map(p=>chieu(p).map(v=>v.toFixed(1)).join(' ')).join('L'):'';
const VONG=[];for(let i=0;i<=72;i++)VONG.push(tren(0,i*5));
const NHAN=$$('.nx-nh [data-p]').map(e=>{const[x,y]=e.dataset.p.split(',').map(Number);return{e,p:[x,y,cz(x,y)+60]}});
const LA=$$('.nx-nh [data-az]').map(e=>({e,p:tren(0,+e.dataset.az).map((v,i)=>i<2?TAM[i]+(v-TAM[i])*1.09:v)}));

/* ---------- máy quay ---------- */
const cam={a:-.18,e:.60,k:1};let xoay=0;
function kho(){W=san.clientWidth;H=san.clientHeight;if(!W)return;L=nho()?0:$('.bd-trai').offsetWidth-30;R.setSize(W,H,false);C.aspect=W/H;K=nho()?0:$('.nx-dk').offsetHeight+82;C.setViewOffset(W,H,-L/2,K/2,W,H);C.updateProjectionMatrix();ban=1}
let quay=0;function ve(t){if(!mo()){quay=0;return}requestAnimationFrame(ve);if(document.hidden||!W)return;buocChay(t);if(!ban)return;ban=0;
 const w=(W-L)/H,hc=(H-K)/H,tn=Math.tan(12*rad),r=Math.max(9700/(tn*w),(nho()?7300:7350)/(tn*hc))*cam.k,c=Math.cos(cam.e)*r,z=nho()?1900:2300;C.position.set(TAM[0]+Math.sin(cam.a)*c,TAM[1]-Math.cos(cam.a)*c,z+Math.sin(cam.e)*r);C.lookAt(TAM[0],TAM[1],z);C.updateMatrixWorld();R.render(S,C);
 for(const n of NHAN){const p=chieu(n.p);n.e.style.transform=`translate(${p[0]}px,${p[1]}px) translate(-50%,-50%)`}
 for(const n of LA){const p=chieu(n.p);n.e.style.transform=`translate(${p[0]}px,${p[1]}px) translate(-50%,-50%)`}
 const s=troi(TT.ngay,TT.phut);$('.vg').setAttribute('d',net(VONG));$('.cx').setAttribute('d',net(C0));$('.ch').setAttribute('d',net(CH));$('.cd').setAttribute('d',net(CD));
 const m=$('.nx-mt'),hien=s.a>-.5&&TT.che==='gio';m.style.opacity=hien?1:0;if(hien){const p=chieu(tren(s.a,s.az));m.style.transform=`translate(${p[0]}px,${p[1]}px)`;m.style.setProperty('--t',Math.min(1,Math.max(0,(s.a-3)/25)).toFixed(2));const q=TT.diem&&chieu([TT.diem.x,TT.diem.y,cz(TT.diem.x,TT.diem.y)]),l=$('.tia');l.style.opacity=TT.diem&&TT.diem.nang?.9:0;if(q)l.setAttribute('d','M'+p.join(' ')+'L'+q.join(' '))}else $('.tia').style.opacity=0;
 if(TT.diem){const p=chieu([TT.diem.x,TT.diem.y,cz(TT.diem.x,TT.diem.y)]);$('.nx-ghim').style.transform=`translate(${p[0]}px,${p[1]}px)`}}

/* ---------- một điểm: đường chân trời thật, giờ nắng tới và khuất ---------- */
function chanTroi(x,y){const z0=gx.lay(gx.h,x,y)+2,o=new Float32Array(360);for(let i=0;i<360;i++){const dx=Math.sin(i*rad),dy=Math.cos(i*rad);let m=-.9;for(let d=90;d<28000;d+=Math.max(45,d*.012)){const X=x+dx*d,Y=y+dy*d;let z;if(gx.trong(X,Y))z=gx.lay(gx.h,X,Y);else if(gv.trong(X,Y))z=gv.lay(gv.h,X,Y);else break;const a=Math.atan2(z-z0-d*d/14.8e6,d)/rad;if(a>m)m=a}o[i]=m}return o}
const chan=(o,az)=>{const i=Math.floor(az)%360,f=az-Math.floor(az);return o[i]*(1-f)+o[(i+1)%360]*f};
function ngayCua(ct,n){let moc=0,lan=0,toi=0,khuat=0,co=0;const b=[];for(let p=300;p<=1140;p++){const s=troi(n,p),phang=s.a>-.27;if(phang){if(!moc)moc=p;lan=p}const c=phang&&s.a+.27>chan(ct,s.az);if(c){if(!toi)toi=p;khuat=p;co++}b.push(c?1:0)}return{moc,lan,toi,khuat,co,b}}
function chon(x,y,ten){TT.diem={x,y,ten,ct:chanTroi(x,y)};$$('.nx-noi button').forEach(b=>b.setAttribute('aria-pressed',b.textContent===ten));$('.nx-ghim').hidden=false;the();ban=1}

const S1=$('#gio'),S2=$('#ngay');
function the(){const d=TT.diem;if(!d)return;const n=ngayCua(d.ct,TT.ngay);d.n=n;
 $('.t-ten').textContent=d.ten;$('.t-cao').textContent=t.cao(Math.round(gx.lay(gx.h,d.x,d.y)/10)*10);$('.t-toi').textContent=gio(tron(n.toi));$('.t-khuat').textContent=gio(tron(n.khuat));const c=tron(n.co);$('.t-co').textContent=t.dai(Math.floor(c/60),c%60);
 const s=tron(n.toi-n.moc),k=tron(n.lan-n.khuat),q=troi(TT.ngay,n.khuat);$('.t-cau').innerHTML='<span>'+t.sang(s>=10?s:0)+'</span><span>'+t.chieu(k>=10?k:0)+'</span>';let tr0={a:0};for(let p=660;p<780;p++){const u=troi(TT.ngay,p);if(u.a>tr0.a)tr0=u}const ng0=Math.round(90-tr0.a),bac=tr0.az<90||tr0.az>270;
 $('.t-huong').innerHTML='<span>'+t.trua(ng0,bac)+'</span><span>'+t.cuoi(Math.round(Math.abs(q.az-270)),q.az>270)+'</span>';
 const g=[];let tr=n.b[0],dau=0;for(let i=1;i<=n.b.length;i++)if(i===n.b.length||n.b[i]!==tr){const a=dau/8.4,b=i/8.4;g.push(`${tr?'#e2914f':'#b9b29c'} ${a.toFixed(1)}% ${b.toFixed(1)}%`);tr=n.b[i];dau=i}S1.style.setProperty('--ray','linear-gradient(90deg,'+g.join(',')+')');
 bongDoi();luc()}
/* hai ô nhỏ: đứng ở đó nhìn ra đông và tây, đồi che tới đâu, mặt trời lên xuống chỗ nào */
function bongDoi(){const d=TT.diem;for(const[k,a0]of[['d',50],['t',230]]){const X=a=>(a-a0)*2,Y=a=>78-a*3.6,p=[];for(let a=a0;a<=a0+80;a++)p.push(X(a).toFixed(1)+' '+Y(Math.max(-.5,d.ct[a])).toFixed(1));$('.h-'+k+' .doi').setAttribute('d','M0 84L'+p.join('L')+'L160 84Z');const o=[];for(let q=300;q<=1140;q+=5){const s=troi(TT.ngay,q);if(s.az>=a0-4&&s.az<=a0+84&&s.a>-2&&s.a<24)o.push(X(s.az).toFixed(1)+' '+Y(s.a).toFixed(1))}$('.h-'+k+' .duong').setAttribute('d',o.length?'M'+o.join('L'):'')}}
function luc(){const s=troi(TT.ngay,TT.phut),d=TT.diem;$('.g-gio').textContent=gio(TT.phut);S1.setAttribute('aria-valuetext',gio(TT.phut));if(d){d.nang=TT.che==='gio'&&s.a>-.27&&s.a+.27>chan(d.ct,s.az);const e=$('.g-tt');e.textContent=s.a<=-.27?(TT.phut>720?t.lan:t.chua):d.nang?t.nang:t.bong;bd.classList.toggle('co-nang',!!d.nang);
  for(const[k,a0]of[['d',50],['t',230]]){const m=$('.h-'+k+' .mt');m.setAttribute('cx',(s.az-a0)*2);m.setAttribute('cy',78-s.a*3.6);m.style.opacity=s.az>=a0&&s.az<=a0+80&&s.a<22&&s.a>-2?1:0}}}
let ngayCu=0;
function moi(){const s=troi(TT.ngay,TT.phut),v=huongv(s.a,s.az);U.a.value=s.a;U.mt.value.set(v[0],v[1],v[2]);if(TT.che==='gio'){if(s.a>-.3){quet(gv,s.a,s.az);quet(gx,s.a,s.az,gv,bong)}else bong.fill(0);tb.needsUpdate=true}
 if(ngayCu!==TT.ngay){ngayCu=TT.ngay;C0=cung(TT.ngay);const c=t.ngay(...lich(TT.ngay));$('.g-ngay').textContent=c;S2.setAttribute('aria-valuetext',c);the();if(TT.che==='ca')caNgay()}else luc();ban=1}
/* cả ngày: cộng dồn từng 15 phút, ra số giờ mỗi chỗ có thể đón nắng */
let hen=0;function caNgay(){clearTimeout(hen);hen=setTimeout(()=>{const tg=new Float32Array(N),b=new Uint8Array(N);for(let p=315;p<1130;p+=15){const s=troi(TT.ngay,p);if(s.a<.2)continue;quet(gv,s.a,s.az);quet(gx,s.a,s.az,gv,b);for(let i=0;i<N;i++)tg[i]+=b[i]}
 for(let i=0;i<N;i++)tg[i]*=.25/255;const m=[...tg].filter((_,i)=>i%37===0).sort((a,b)=>a-b),lo=Math.floor(m[Math.floor(m.length*.03)]*2)/2,hi=Math.ceil(m[Math.floor(m.length*.97)]*2)/2;for(let i=0;i<N;i++)cd[i]=Math.max(0,Math.min(1,(tg[i]-lo)/(hi-lo)))*255;tc.needsUpdate=true;$('.cg-lo').textContent=t.g(String(lo).replace('.',','));$('.cg-hi').textContent=t.g(String(hi).replace('.',','));ban=1},30)}
function che(k){TT.che=k;bd.dataset.che=k;U.cn.value=k==='ca'?1:0;dung();$$('.nx-che button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.c===k));if(k==='ca')caNgay();moi()}

/* ---------- chạy cả ngày ---------- */
let ch=null;const nut=$('.nx-chay');
function chay(tu,den,ms){ch={tu,den,ms,t:0};nut.setAttribute('aria-pressed','true');nut.setAttribute('aria-label',t.dung)}
function dung(){ch=null;nut.setAttribute('aria-pressed','false');nut.setAttribute('aria-label',t.chay)}
function buocChay(t){if(!ch)return;if(!ch.t)ch.t=t;const k=Math.min(1,(t-ch.t)/ch.ms);TT.phut=ch.tu+(ch.den-ch.tu)*k;S1.value=TT.phut;moi();if(k===1){TT.phut=Math.round(ch.den);dung();moi()}}
nut.onclick=()=>{if(ch)return dung();const a=TT.phut>1090?320:TT.phut;chay(a,1120,(1120-a)*17)};
S1.oninput=()=>{dung();TT.phut=+S1.value;moi()};S2.oninput=()=>{TT.ngay=+S2.value;moi()};
$$('.nx-che button').forEach(b=>b.onclick=()=>che(b.dataset.c));
$$('.nx-noi button').forEach(b=>b.onclick=()=>{const[x,y]=b.dataset.d.split(',').map(Number);chon(x,y,b.textContent)});
$$('.nx-mua button').forEach(b=>b.onclick=()=>{const tu=TT.ngay,den=+b.dataset.n,t0=performance.now();if(IT){TT.ngay=den;S2.value=den;return moi()}(function f(t){const k=Math.min(1,(t-t0)/700),e=1-(1-k)**3;TT.ngay=Math.max(1,Math.round(tu+(den-tu)*e));S2.value=TT.ngay;moi();if(k<1)requestAnimationFrame(f)})(t0)});

/* ---------- tay: kéo xoay, chạm chọn điểm ---------- */
const tia=new T.Raycaster(),ng=new Map();let ha=null,kc=0;
function bam(e){const r=san.getBoundingClientRect();tia.setFromCamera(new T.Vector2((e.clientX-r.left)/W*2-1,1-(e.clientY-r.top)/H*2),C);const h=tia.intersectObject(dat)[0];if(!h||Math.abs(h.point.x)>gx.sx*.44||Math.abs(h.point.y)>gx.sy*.44)return;chon(h.point.x,h.point.y,t.diem)}
san.addEventListener('pointerdown',e=>{if(e.target.closest('button,input'))return;san.setPointerCapture(e.pointerId);ng.set(e.pointerId,e);ha=ng.size===1?{x:e.clientX,y:e.clientY,t:e.timeStamp}:null});
san.addEventListener('pointermove',e=>{const o=ng.get(e.pointerId);if(!o)return;ng.set(e.pointerId,e);if(ng.size===1){cam.a-=(e.clientX-o.clientX)*.006;if(e.pointerType==='mouse')cam.e=Math.max(.25,Math.min(1.4,cam.e+(e.clientY-o.clientY)*.005))}else{const[a,b]=[...ng.values()],k=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);if(kc)cam.k=Math.max(.35,Math.min(1.3,cam.k*kc/k));kc=k}ban=1});
for(const k of['pointerup','pointercancel'])san.addEventListener(k,e=>{ng.delete(e.pointerId);kc=0;const h=ha;ha=null;if(k==='pointerup'&&h&&Math.hypot(e.clientX-h.x,e.clientY-h.y)<8&&e.timeStamp-h.t<600)bam(e)});
san.addEventListener('wheel',e=>{if(e.ctrlKey||e.metaKey){e.preventDefault();cam.k=Math.max(.35,Math.min(1.3,cam.k*Math.exp(e.deltaY*.004)));ban=1}},{passive:false});
const ro=new ResizeObserver(kho);ro.observe(san);ro.observe($('.nx-dk'));
{const b=$('.nx-noi button'),[x,y]=b.dataset.d.split(',').map(Number);chon(x,y,b.textContent)}
moi();let lan0=1;
return{TT,troi,ngayCua,chanTroi,cam,
 mo(){kho();ban=1;if(!quay){quay=1;requestAnimationFrame(ve)}san.classList.add('xong');if(lan0&&!IT){TT.phut=330;S1.value=330;moi();setTimeout(()=>mo()&&chay(330,960,6500),450)}lan0=0},
 tat(){dung()}};
}
