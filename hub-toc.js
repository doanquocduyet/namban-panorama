/* Mục lục ảnh PA5 của 3 hub — phần chạy khi cuộn (Chú duyệt 29/12/2026).
   Điện thoại: nút tên phần đang đọc + bảng trượt. Máy tính: hàng tên các phần dính dưới menu.
   Danh sách phần đọc từ khối .hub-toc có sẵn trong HTML (tools/add-hub-toc.py). Không có JS thì mục lục vẫn dùng được. */
(function(){
  var box=document.querySelector('.hub-toc'), top=document.querySelector('body > nav')||document.querySelector('nav'), end=document.querySelector('.hub-end');
  if(!box||!top||!end) return;
  var it=[].map.call(box.querySelectorAll('.hub-toc-g a'),function(a){
    return {id:a.hash.slice(1), s:document.getElementById(a.hash.slice(1)), n:a.querySelector('.n').textContent, t:a.querySelector('.t').innerHTML,
      k:a.getAttribute('data-s')||a.querySelector('.t').innerHTML, u:a.getAttribute('data-u'), img:a.querySelector('img').getAttribute('src')};
  }).filter(function(x){return x.s;});
  if(it.length<2) return;
  var N=it.length, cur=0, shown=-1, calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function el(tag,cls,html){var e=document.createElement(tag); e.className=cls; e.innerHTML=html; return e;}
  function pic(x){return '<img src="'+x.img+'" alt="" width="46" height="46" loading="lazy" decoding="async">';}

  var bar=el('div','hub-bar','<div class="r">'+it.map(function(x){return '<a href="#'+x.id+'"><i>'+x.n+'</i>'+x.k+'</a>';}).join('')+'<span class="ln"></span></div>');
  bar.setAttribute('role','navigation'); bar.setAttribute('aria-label','Các phần trong trang');
  var pill=el('div','hub-pill','<button type="button" class="m" aria-haspopup="dialog"></button><button type="button" class="nx" aria-label="Sang phần tiếp theo">↓</button><span class="pg"></span>');
  var sheet=el('dialog','hub-sheet','<div class="g"></div><p class="hub-toc-k">'+box.querySelector('.hub-toc-k').innerHTML+'</p>'+
    it.map(function(x){return '<a href="#'+x.id+'">'+pic(x)+'<i>'+x.n+'</i><b>'+x.t+'</b><small>'+x.u+'</small></a>';}).join(''));
  sheet.setAttribute('aria-label','Các phần trong trang');
  document.body.appendChild(bar); document.body.appendChild(pill); document.body.appendChild(sheet);

  var bl=bar.querySelectorAll('a'), sl=sheet.querySelectorAll('a'), ln=bar.querySelector('.ln'), m=pill.querySelector('.m'), nx=pill.querySelector('.nx'), pg=pill.querySelector('.pg');
  m.onclick=function(){ if(sheet.showModal) sheet.showModal(); };
  nx.onclick=function(){ it[Math.min(N-1,cur+1)].s.scrollIntoView({behavior:calm?'auto':'smooth'}); };
  sheet.addEventListener('click',function(e){ if(e.target===sheet||e.target.closest('a')) sheet.close(); });

  function line(){ var a=bl[cur]; ln.style.left=a.offsetLeft+'px'; ln.style.width=a.offsetWidth+'px'; }
  function upd(){
    tick=0;
    var off=Math.max(0,top.getBoundingClientRect().bottom), e=end.getBoundingClientRect().top, H=innerHeight;
    var on=box.getBoundingClientRect().bottom<off && it[0].s.getBoundingClientRect().top<H*.6 && e>H*.5;
    bar.style.top=off+'px'; bar.classList.toggle('show',on); pill.classList.toggle('show',on);
    cur=0; it.forEach(function(x,i){ if(x.s.getBoundingClientRect().top<off+150) cur=i; });
    var a=it[0].s.getBoundingClientRect().top;
    pg.style.width=Math.max(0,Math.min(1,(H*.5-a)/(e-a)))*100+'%';
    if(cur!==shown){
      shown=cur; var x=it[cur];
      m.innerHTML=pic(x)+'<i>'+x.n+'</i><b>'+x.k+'</b>'; m.setAttribute('aria-label','Đang ở phần '+m.querySelector('b').textContent+'. Mở danh sách các phần');
      nx.hidden=cur===N-1;
      [bl,sl].forEach(function(L){ [].forEach.call(L,function(l,i){ l.classList.toggle('on',i===cur); if(i===cur) l.setAttribute('aria-current','location'); else l.removeAttribute('aria-current'); }); });
      line();
    }
  }
  var tick=0; function ask(){ if(!tick) tick=requestAnimationFrame(upd); }
  addEventListener('scroll',ask,{passive:true}); addEventListener('resize',function(){ line(); ask(); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(line);
  upd();
})();
