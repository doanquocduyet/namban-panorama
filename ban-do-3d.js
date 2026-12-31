/* Bản đồ Nam Ban (/ban-do-nam-ban, /en/nam-ban-map). Mở ra là ảnh nhẹ + vùng bấm được bằng SVG, chạy ngay.
   Bản 3D xoay được (ban-do-3d-xoay.js, three.js) chỉ tải khi người xem bấm nút "Xoay 3D". */
(function(){
'use strict';
var bd=document.getElementById('bd');if(!bd)return;
var EN=(document.documentElement.lang||'vi').indexOf('en')===0,$=function(s){return bd.querySelector(s)},$$=function(s){return[].slice.call(bd.querySelectorAll(s))};
var san=$('.bd-san'),khg=$('.bd-anh'),goi=$('.bd-goi'),ve=$('.bd-ve'),n3=$('.bd-3d'),vien=$('.vien'),svgX=$('.bd-xa svg');
var IT=matchMedia('(prefers-reduced-motion:reduce)').matches,TT={lop:'noi',vc:'',mc:'',EN:EN,IT:IT,doi:null},K={x:0,y:0,w:1,h:1},s=1;
if(IT)$$('animateMotion').forEach(function(a){a.parentNode.remove()});
function nho(){return innerWidth<=900}
/* khung ảnh 4:3; 3D dùng chung khung này nên bật lên là trùng khít */
function khung(){var W=san.clientWidth,H=san.clientHeight;if(!W)return;if(nho()){K.w=Math.min(W*1.14,H*4/3*1.05);K.h=K.w*.75;K.x=(W-K.w)/2;K.y=(H-K.h)/2+8}else{var L=Math.max(40,(W-1320)/2)+430,R=W-L;K.w=Math.min(R*1.06,H*4/3*1.02);K.h=K.w*.75;K.x=L+(R-K.w)/2;K.y=(H-K.h)/2-14}
 khg.style.left=K.x+'px';khg.style.top=K.y+'px';khg.style.width=K.w+'px';khg.style.height=K.h+'px';phong()}
/* phóng tới vùng đang chọn: chỉ là một phép biến hình, không tải gì thêm */
function phong(){var x=0,y=0;s=1;if(TT.vc&&TT.lop!=='noi'){var b=$('.v[data-vung="'+TT.vc+'"]').getBBox(),p=nho(),W=san.clientWidth,H=san.clientHeight,L=p?0:Math.max(40,(W-1320)/2)+430,ww=W-L,k=K.w/1000,t=p?46:20,d=p?26:84;s=Math.min((ww-(p?30:110))/(b.width*k),(H-t-d)/(b.height*k),2.3);x=L+ww/2-(p?0:20)-K.x-(b.x+b.width/2)*k*s;y=t+(H-t-d)/2-K.y-(b.y+b.height/2)*k*s}
 khg.style.transform='translate('+x.toFixed(1)+'px,'+y.toFixed(1)+'px) scale('+s.toFixed(4)+')';khg.style.setProperty('--n',(1/s).toFixed(4));don(x,y)}
/* chữ địa danh: thử phải, trái, trên, dưới; vẫn đè nhau thì chỉ để chấm */
function don(tx,ty){var M=$$('.bd-anh .moc[data-v="'+TT.vc+'"]'),R=[],W=san.clientWidth,hop=function(a,b){return a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]};if(!M.length||TT.lop==='noi')return;
 M=M.map(function(e){var c=e.lastChild;return{e:e,c:c,x:K.x+tx+parseFloat(e.style.left)/100*K.w*s,y:K.y+ty+parseFloat(e.style.top)/100*K.h*s,w:c.offsetWidth,h:c.offsetHeight,m:e.dataset.moc}});
 M.forEach(function(n){R.push([n.x-7,n.y-7,n.x+7,n.y+7,n])});M.sort(function(a,b){return(b.m===TT.mc)-(a.m===TT.mc)});
 M.forEach(function(n){var ok='an';[['p',11,-n.h/2],['t',-11-n.w,-n.h/2],['l',-n.w/2,-10-n.h],['x',-n.w/2,10]].some(function(c){var r=[n.x+c[1]-3,n.y+c[2]-1,n.x+c[1]+n.w+3,n.y+c[2]+n.h+1];if(r[0]<4||r[2]>W-4||R.some(function(q){return q[4]!==n&&hop(r,q)}))return false;R.push(r);ok=c[0];return true});n.c.className=ok})}
function ghi(){
 bd.dataset.lop=TT.lop;bd.classList.toggle('chon',!!TT.vc);
 $$('.bd-lop button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===TT.lop)});
 $$('.bd-p').forEach(function(p){p.hidden=p.dataset.l!==(TT.vc?'vung':TT.lop)});
 $$('.bd-v').forEach(function(v){v.hidden=v.dataset.v!==TT.vc});
 $$('.bd-anh [data-v]').forEach(function(e){e.hidden=e.dataset.v!==TT.vc;e.classList.toggle('on',e.dataset.moc===TT.mc)});
 $$('.v').forEach(function(p){p.classList.toggle('on',p.dataset.vung===TT.vc)});svgX.classList.toggle('co',!!TT.vc);vien.setAttribute('d',TT.vc?$('.v[data-vung="'+TT.vc+'"]').getAttribute('d'):'');
 $$('.bd-m button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.moc===TT.mc)});
 $$('.bd-v').forEach(function(v){var g=v.querySelector('.bd-g');if(!g)return;var b=TT.mc&&v.querySelector('button[data-moc="'+TT.mc+'"]');g.textContent='';g.hidden=!b;if(!b)return;var t=document.createElement('span');t.textContent=b.dataset.g;g.append(t);if(b.dataset.u){var a=document.createElement('a');a.href=b.dataset.u;a.textContent=(EN?'Read more':'Đọc bài này')+' →';g.append(a)}});
 ve.hidden=!TT.vc;goi.classList.add('an');
 if(TT.lop!=='noi')$$('.bd-xa img').forEach(function(i){i.loading='eager'});
 if(TT.vc&&nho())$$('.bd-xa img').forEach(function(i){i.sizes='200vw'});
 phong();if(TT.doi&&TT.lop!=='nang')TT.doi();
 try{history.replaceState(null,'',TT.vc?'#'+TT.vc:TT.lop==='ranh'?'#ranh':TT.lop==='cao'?'#do-cao':TT.lop==='nang'?'#nang':location.pathname+location.search)}catch(e){}}
TT.lopMoi=function(k){if(k==='nang'&&!NX)return nang();if(NX&&TT.lop==='nang'&&k!=='nang')NX.tat();TT.lop=k;TT.vc=TT.mc='';ghi();if(k==='nang')NX.mo()};
/* Lớp nắng: tải khi bấm lần đầu (khoảng 1 MB), dựng xong mới chuyển lớp để khung không giật */
var NX=null,dt=0;function nang(){var b=$('.bd-lop [data-l=nang]');if(dt||!b)return;dt=1;var a=b.textContent;b.style.minWidth=b.offsetWidth+'px';b.textContent=EN?'Loading…':'Đang tải…';
 import('/ban-do-nang.js?v=1').then(function(m){return m.bat(bd,TT)}).then(function(x){NX=x;b.textContent=a;b.style.minWidth='';TT.lopMoi('nang')}).catch(function(e){if(window.console)console.warn('ban-do-nang',e);b.textContent=a;b.hidden=true}).then(function(){dt=0})}
TT.vung=function(k){TT.vc=k;TT.mc='';if(TT.lop==='noi')TT.lop='ranh';ghi()};
TT.moc=function(k){TT.mc=TT.mc===k?'':k;ghi();if(nho()){var r=san.getBoundingClientRect();if(r.top<50||r.top>innerHeight*.45)scrollTo({top:scrollY+r.top-110,behavior:IT?'auto':'smooth'})}};
TT.khung=K;TT.nho=nho;
bd.addEventListener('click',function(e){var t=e.target.closest('[data-l],[data-vung],[data-moc],.bd-ve,.bd-lui');if(!t||!bd.contains(t)||t.classList.contains('bd-p'))return;
 if(t.classList.contains('bd-ve')||t.classList.contains('bd-lui'))TT.vung('');else if(t.dataset.moc)TT.moc(t.dataset.moc);else if('vung' in t.dataset){if(TT.lop==='noi')TT.vung(t.dataset.vung);else if(t.dataset.vung!==TT.vc||t.closest('.bd-p'))TT.vung(t.dataset.vung);else if(TT.mc)TT.moc(TT.mc)}else if(t.closest('.bd-lop'))TT.lopMoi(t.dataset.l)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&TT.vc)TT.vung('')});
n3.addEventListener('click',function(){if(bd.classList.contains('co3d')){bd.classList.remove('co3d');n3.setAttribute('aria-pressed','false');n3.lastChild.textContent=n3.dataset.a;if(TT.dung)TT.dung();return}
 n3.lastChild.textContent=n3.dataset.t;n3.disabled=true;
 import('/ban-do-3d-xoay.js?v=3').then(function(m){return m.bat(bd,TT)}).then(function(){bd.classList.add('co3d');n3.setAttribute('aria-pressed','true');n3.lastChild.textContent=n3.dataset.b}).catch(function(e){n3.lastChild.textContent=n3.dataset.a;if(window.console)console.warn('ban-do-3d',e);n3.hidden=true}).then(function(){n3.disabled=false})});
var c=document.createElement('canvas');if(!c.getContext('webgl2')){n3.hidden=true;var bn=$('.bd-lop [data-l=nang]');if(bn)bn.hidden=true}
new ResizeObserver(khung).observe(san);khung();requestAnimationFrame(function(){bd.classList.add('em')});
var h=location.hash.slice(1);if(h==='nang')TT.lopMoi('nang');else if(h==='ranh'||h==='do-cao')TT.lopMoi(h==='ranh'?'ranh':'cao');else if(h&&$$('.bd-v').some(function(v){return v.dataset.v===h}))TT.vung(h);else setTimeout(function(){goi.classList.add('an')},9000);
addEventListener('load',function(){setTimeout(function(){$$('.bd-xa img').forEach(function(i){i.loading='eager'})},800)});
})();
