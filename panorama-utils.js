/* KHỐI LIÊN HỆ TRẦM CUỐI BÀI — chỉ bài đất/mua bán/thị trường/BĐS/index.
   Đặt sau nội dung, trước footer. Chữ trầm, không nút, không "ngay".
   Chạy TRƯỚC bước rewrite tel→Zalo bên dưới để số trong khối cũng được rewrite. */
(function(){
  try{
    var IN=["namban-index","dat-khu-nghi-duong-nam-ban","nguoi-nam-ban-the-nao","luat-dat-dai-moi-nam-ban","dat-nam-ban-dinh-quy-hoach","du-an-nam-ban","dat-nam-ban-khi-nao-thi-truong-phuc-hoi","tiem-nang-dau-tu","quy-hoach-2050","ban-do-quy-hoach-nam-ban",
      "chi-phi-dat-dai-nam-ban","dat-nam-ban-chua-xay","xem-dat-nam-ban-chua-mua-duoc","dai-hoc-da-lat-nam-ban","mua-nha-nam-ban-khong-o","vi-sao-nam-ban-nhieu-giao-dich","dat-nam-ban-kinh-doanh-gi","truoc-khi-xuong-tien","so-sanh-nam-ban-bao-loc-da-lat","doc-lo-dat","doc-lo-dat-02-view-ho",
      "khu-nao-o-nam-ban","doc-the-dat-nam-ban","len-tho-cu-het-bao-nhieu-tien","ban-dat-nam-ban",
      "mua-dat-nam-ban","mua-dat-co-vuon-ca-phe","mua-dat-co-vuon-bo","mua-dat-duong-gia-nam-ban",
      "mua-vuon-ca-phe-nam-ban","vua-mua-dat-nam-ban-lam-gi","sap-nhap-nam-ban-dat","nam-ban-thuoc-xa-nao",
      "dat-gan-da-lat","nam-ban-hay-di-linh","nam-ban-hay-mang-den","nam-ban-hay-cau-dat","nam-ban-hay-da-lat","dat-nen-hay-dat-vuon-nam-ban","dat-lam-farmstay-nam-ban","nam-ban-hay-ta-dung","dau-tam-nam-ban","cau-tong-doi-nam-ban",
      "cay-xang-petro-moi-o-nam-ban","san-bay-lien-khuong-mo-lai","homestay-nam-ban-co-lai-khong",
      "vuon-bo-loi-bao-nhieu","dat-nam-ban-trong-cay-gi","rau-hoa-cay-do-la-nam-ban",
      "ho-bai-cong-nam-ban","nam-ban-hay-don-duong","duong-ha-bac-nam-ban","nam-ban-va-nam-ha",
      "mua-dat-da-lat-chon-nam-ban","quy-trinh-mua-dat-nam-ban","tram-sac-nam-ban",
      "dinh-gia-dat-nam-ban","mua-mua-nam-ban","mua-dat-nam-ban-de-lam-gi","dat-nam-ban-cuoi-tuan",
      "kinh-nghiem-mua-dat-nam-ban","mua-chung-dat-nam-ban","brief-02","brief-03",
      "dat-nam-ban-duong-dat","dat-nam-ban-tho-cu-san","lo-dat-nam-ban-binh-thuong",
      "mua-nha-xay-san-nam-ban","dat-rao-nam-ban-so-ghi-xa-khac","vuon-ca-phe-nam-ban-tra-them-bao-nhieu","cao-toc-bao-loc-lien-khuong-nam-ban","di-xem-dat-nam-ban-mua-kho","dat-nam-ban-xuong-gia-ban-hay-giu","chuan-bi-truoc-khi-ban-dat-nam-ban","mua-dat-nam-ban-hop-dong-uy-quyen","coc-dat-nam-ban","loi-di-chung-dat-nam-ban","mua-dat-nam-ban-co-nguoi-dang-canh-tac","ho-tu-liem-nam-ban","ho-thanh-tri-nam-ban","giu-dat-nam-ban-tu-xa","ho-o-nam-ban","xay-nha-nho-nam-ban-bao-nhieu-tien","view-panorama-nam-ban","hoa-o-nam-ban","ho-me-linh-nam-ban-cam-ly-thuong","10-10-1975-nam-ban","nha-go-nam-ban","nha-go-thong-nam-ban","dat-giap-rung-thong-nam-ban","xay-nha-giap-ho-nam-ban","xay-nha-giap-suoi-nam-ban","xay-nha-giap-rung-thong-nam-ban","dat-giap-ho-nam-ban","dat-giap-suoi-nam-ban",
      /* thêm 13/9/2026 — đợt rà khối liên hệ: 11 bài nhãn [ĐẤT] thuần + 2 bài badge Đầu tư + bài đất lâm nghiệp */
      "chuyen-muc-dich-su-dung-dat-nam-ban","dat-dong-thanh-nam-ban","dat-gia-lam-nam-ban",
      "dat-me-linh-nam-ban","dat-trung-tam-nam-ban","dat-vuon-nam-ban-xay-duoc-gi",
      "nen-xem-khu-nao-o-nam-ban","nhan-tien-den-bu-dat-nen-lam-gi","tach-thua-dat-nam-ban",
      "tra-cuu-dat-nam-ban","xay-nha-o-nam-ban","mua-dat-nam-ban-500-trieu-1-ty",
      "quy-hoach-chung-nam-ban","dat-nguon-goc-lam-nghiep-nam-ban","doc-tin-rao-dat-nam-ban",
      /* thêm 17/9/2026 — /do-cao-nam-ban có hẳn một mục đọc độ cao của LÔ (dốc, taluy,
         chênh mặt đường) và dẫn sang /truoc-khi-xuong-tien, nên thuộc diện §2.2 */
      "do-cao-nam-ban",
      /* thêm 26/9/2026 — bài chi phí san lấp, làm hạ tầng một lô đất: phân tích chi phí đất, thuộc diện §2.2 */
      "chi-phi-san-lap-ha-tang-nam-ban",
      /* thêm 26/9/2026 — đọc giá rao, bẫy đất rẻ: bài thị trường, thuộc diện §2.2 */
      "dat-nam-ban-gia-re",
      /* thêm 4/10/2026 — đất nền ngang 5m 500–700 triệu: bài thị trường đất, thuộc diện §2.2 */
      "dat-nen-nam-ban-ngang-5m",
      /* thêm 5/10/2026 — thủ tục lên thổ cư: bài pháp lý đất, cùng nhóm với chuyển mục đích + lên thổ cư, thuộc diện §2.2 */
      "thu-tuc-len-tho-cu-nam-ban",
      /* thêm 12/10/2026 — danh sách kiểm khi mua đất Nam Ban: bài mua bán đất, thuộc diện §2.2 */
      "mua-dat-nam-ban-can-kiem-tra-gi",
      /* thêm 26/9/2026 — bảng giá đất nhà nước, bài đất, thuộc diện §2.2 */
      "bang-gia-dat-nam-ban",
      /* thêm 14/12/2026 — đề xuất Đèo Cả đổi 3.980 ha đất Nam Ban lấy đường BT: bài đất/đầu tư, thuộc diện §2.2 */
      "deo-ca-nam-ban",
      /* thêm 26/9/2026 — đấu giá đất, bài thị trường, thuộc diện §2.2 */
      "dau-gia-dat-nam-ban",
      /* thêm 26/9/2026 — hợp tác canh tác, bài giữ đất / cho thuê đất, thuộc diện §2.2 */
      "hop-tac-canh-tac-dat-nam-ban",
      /* thêm 1/10/2026 — cụm thị trường đất Nam Ban 2026 (6 tháng, quý 3, bài trụ), thuộc diện §2.2 */
      "thi-truong-dat-nam-ban-6-thang-dau-nam-2026","thi-truong-dat-nam-ban-quy-3-2026","thi-truong-dat-nam-ban-2026",
      /* thêm 1/10/2026 — đất phân lô Nam Ban: bài đất / mua bán, thuộc diện §2.2 */
      "dat-phan-lo-nam-ban",
      /* thêm 3/10/2026 — vùng ven Đà Lạt nào tốt nhất, đất ven Đà Lạt nên mua ở đâu: bài chọn vùng mua đất, thuộc diện §2.2 */
      "vung-ven-da-lat-nao-tot-nhat",
      /* thêm 20/10/2026 — kinh doanh bất động sản ở Nam Ban (môi giới, mua bán, chia lô, cho thuê, dịch vụ): bài thị trường / mua bán đất, thuộc diện §2.2 */
      "kinh-doanh-bat-dong-san-nam-ban"];
    var slug=(location.pathname||"").replace(/\/+$/,"").split("/").pop().replace(/\.html$/,"");
    if(slug===""||IN.indexOf(slug)===-1)return;
    if(document.getElementById("pm-endcontact"))return;
    var st=document.createElement("style");
    st.textContent=
      ".pm-endcontact{max-width:720px;margin:38px auto 8px;padding:22px 24px 0;border-top:1px solid var(--line,#e1d9c8);}"+
      ".pm-endcontact .pm-ec-q{font-size:14px;color:var(--muted,#6e6759);margin:0 0 6px;letter-spacing:.2px;line-height:1.55;}"+
      ".pm-endcontact .pm-ec-a{font-family:'Fraunces',serif;font-size:18px;color:var(--forest,#2f4034);margin:0;letter-spacing:.3px;}"+
      ".pm-endcontact .pm-ec-a a{color:var(--forest,#2f4034);text-decoration:none;border-bottom:1px solid var(--line,#e1d9c8);padding-bottom:1px;transition:color .2s;}"+
      ".pm-endcontact .pm-ec-a a:hover{color:var(--clay,#9d5d38);}"+
      ".pm-endcontact .pm-ec-dot{color:var(--stone-text,#726a5c);margin:0 8px;}"+
      ".art-body .pm-endcontact{margin-left:0;margin-right:0;padding-left:0;padding-right:0;}";
    document.head.appendChild(st);
    var block=document.createElement("div");
    block.id="pm-endcontact"; block.className="pm-endcontact";
    /* Câu hỏi riêng theo trang — khớp đúng câu người đọc đang nghĩ (25/9/2026: Index nhắc
       "giá rao chưa phải giá chốt" nhiều lần nên câu tự nảy ra là "vậy giá chốt bao nhiêu"). */
    var QS={"namban-index":"Muốn biết một lô cụ thể đang chốt quanh mức nào?"};
    var q=QS[slug]||"Có câu hỏi về một khu cụ thể ở Nam Ban?";
    block.innerHTML='<p class="pm-ec-q">'+q+'</p>'+
      '<p class="pm-ec-a"><a href="tel:0978758788">0978 758 788</a>'+
      '<span class="pm-ec-dot">·</span>'+
      '<a href="https://zalo.me/0978758788" target="_blank" rel="noopener">Zalo</a></p>';
    /* Trang tự chừa chỗ (#pm-endcontact-slot) thì đặt vào đó — Index đặt ngay dưới câu chốt founder. */
    var slot=document.getElementById("pm-endcontact-slot");
    var body=document.querySelector(".art-body");
    if(slot){ slot.appendChild(block); }
    else if(body){ body.appendChild(block); }
    else{
      var footer=document.querySelector("footer");
      if(footer){ var w=document.createElement("div"); w.className="wrap"; w.appendChild(block); footer.parentNode.insertBefore(w,footer); }
    }
  }catch(e){}
})();

/* LIÊN HỆ: email → Gmail (mọi máy); số điện thoại → Zalo trên PC (mobile giữ gọi) */
(function(){
  try{
    /* mailto: → Gmail cho MỌI thiết bị. Universal link: iPhone/Android có Gmail app
       sẽ mở thẳng app soạn thư; không có app thì mở Gmail web. PC mở Gmail web.
       mailto: trong HTML giữ làm fallback nếu JS tắt. */
    var GMAIL='https://mail.google.com/mail/?view=cm&fs=1&to=nambanpanorama@gmail.com';
    var mails=document.querySelectorAll('a[href^="mailto:nambanpanorama@gmail.com"]');
    for(var j=0;j<mails.length;j++){
      var m=mails[j];
      m.setAttribute('href',GMAIL);
      m.setAttribute('target','_blank');
      m.setAttribute('rel','noopener');
      m.setAttribute('title','Soạn mail gửi Nam Ban Panorama');
    }
    /* tel: → Zalo CHỈ trên PC; điện thoại giữ tel: để bấm gọi */
    var isPhone=/Android|iPhone|iPod|Windows Phone|BlackBerry|IEMobile|Opera Mini|Mobile/i.test(navigator.userAgent||'');
    if(isPhone)return;
    var ZALO='https://zalo.me/0978758788';
    var links=document.querySelectorAll('a[href^="tel:0978758788"]');
    for(var i=0;i<links.length;i++){
      var a=links[i];
      a.setAttribute('href',ZALO);
      a.setAttribute('target','_blank');
      a.setAttribute('rel','noopener');
      a.setAttribute('title','Nhắn Zalo 0978 758 788');
    }
  }catch(e){}
})();

/* "CẬP NHẬT LẦN CUỐI" — lấy ngày THẬT từ JSON-LD dateModified (không thể lùi khống) */
(function(){
  try{
    var pub=null, mod=null, anyMod=null;
    var S=document.querySelectorAll('script[type="application/ld+json"]');
    for(var i=0;i<S.length;i++){
      var d; try{d=JSON.parse(S[i].textContent);}catch(e){continue;}
      var arr=d['@graph']?d['@graph']:[d];
      for(var j=0;j<arr.length;j++){
        var o=arr[j], ty=o&&o['@type'];
        if(ty==='Article'||ty==='NewsArticle'||ty==='BlogPosting'){
          if(o.datePublished) pub=String(o.datePublished).slice(0,10);
          if(o.dateModified) mod=String(o.dateModified).slice(0,10);
        }else if(o&&o.dateModified){ var dm=String(o.dateModified).slice(0,10); if(!anyMod||dm>anyMod) anyMod=dm; }
      }
    }
    /* trang không có Article (FAQPage, CollectionPage…): chỉ đồng bộ ô ngày tĩnh đã có sẵn, không chèn dòng mới */
    if(!mod&&anyMod&&document.getElementById('pm-updated')) mod=anyMod;
    if(!mod) return;                 /* không có ngày sửa → không hiện */
    if(pub && mod<=pub) return;       /* chưa sửa sau khi đăng → chỉ giữ ngày đăng */
    var p=mod.split('-');
    var label=((document.documentElement.lang||'vi').slice(0,2)==='vi'?'Cập nhật ':'Updated ')+parseInt(p[2],10)+'/'+parseInt(p[1],10)+'/'+p[0];
    /* đã có bản tĩnh (tools/sync-updated-date.py, cho bot không chạy JS) → chỉ đồng bộ chữ/ngày, không chèn thêm */
    var st=document.getElementById('pm-updated');
    if(st){ var tm=st.tagName==='TIME'?st:st.querySelector('time'); if(tm){ tm.setAttribute('datetime',mod); tm.textContent=label; } return; }
    var idate=document.querySelector('.issue-date');
    if(idate){
      var s=document.createElement('span');
      s.id='pm-updated'; s.textContent=label;
      s.style.cssText='font-size:11px;letter-spacing:2px;text-transform:uppercase;color:var(--muted,#6e6759);margin-left:14px;';
      idate.parentNode.insertBefore(s, idate.nextSibling);
      return;
    }
    var h1=document.querySelector('.art-header h1,.idx-header h1,h1');
    if(h1){
      var dv=document.createElement('div');
      dv.id='pm-updated'; dv.textContent=label;
      dv.style.cssText='font-size:12px;letter-spacing:1px;text-transform:uppercase;color:var(--muted,#6e6759);margin-top:8px;';
      h1.parentNode.insertBefore(dv, h1.nextSibling);
    }
  }catch(e){}
})();

(function(){
  if(!document.querySelector('.art-body'))return;

  /* 1. READING PROGRESS BAR */
  var bar=document.getElementById('reading-progress')||document.querySelector('.read-progress');
  if(!bar){bar=document.createElement('div');bar.id='reading-progress';document.body.prepend(bar);}
  function updateBar(){
    var st=window.scrollY||document.documentElement.scrollTop;
    var dh=document.documentElement.scrollHeight-window.innerHeight;
    bar.style.width=(dh>0?Math.min(st/dh*100,100):0)+'%';
  }
  window.addEventListener('scroll',updateBar,{passive:true});
  updateBar();

  /* 2. BREADCRUMB from JSON-LD BreadcrumbList */
  var scripts=document.querySelectorAll('script[type="application/ld+json"]');
  var bc=null;
  for(var i=0;i<scripts.length;i++){
    try{var d=JSON.parse(scripts[i].textContent);if(d['@type']==='BreadcrumbList'){bc=d;break;}}catch(e){}
  }
  if(bc&&bc.itemListElement&&bc.itemListElement.length&&!document.querySelector('.crumb')){
    var items=bc.itemListElement.slice().sort(function(a,b){return a.position-b.position;});
    var html=items.map(function(it,idx){
      var sep=idx>0?'<span class="sep">›</span>':'';
      if(idx<items.length-1)return sep+'<a href="'+(it.item||'/')+'">'+it.name+'</a>';
      return sep+'<span>'+it.name+'</span>';
    }).join('');
    var el=document.createElement('div');
    el.className='art-breadcrumb';
    el.innerHTML=html;
    var body=document.querySelector('.art-body');
    if(body)body.insertBefore(el,body.firstChild);
  }
})();

/* MENU MOBILE ĐỒNG BỘ — nâng nav cũ (bật/tắt inline) thành panel trượt xịn.
   Chạy trên MỌI trang: trang đã có panel (#mobileMenu) thì bỏ qua; trang nav cũ
   có .hamburger + link nav thì tự dựng panel, đọc đúng link/nhãn (kể cả ngoại ngữ). */
(function(){
  try{
    var stat=document.getElementById('mobileMenu');
    if(stat){                                                   /* đã có panel tĩnh trong trang */
      /* Một số trang có panel + onclick="toggleMenu()" nhưng QUÊN định nghĩa hàm
         -> menu chết im lặng. Vá tại đây cho cả lớp lỗi này, không sửa tay từng trang. */
      if(typeof window.toggleMenu!=='function'){
        var sov=document.getElementById('menuOverlay'),
            scl=document.getElementById('mobileClose'),
            sham=document.querySelector('.hamburger');
        window.toggleMenu=function(){
          var open=stat.classList.toggle('open');
          if(sov)sov.classList.toggle('open',open);
          if(scl)scl.classList.toggle('open',open);
          if(sham)sham.classList.toggle('is-open',open);
          document.body.style.overflow=open?'hidden':'';
        };
        document.addEventListener('keydown',function(e){
          if(e.key==='Escape'&&stat.classList.contains('open'))window.toggleMenu();
        });
      }
      return;
    }
    var ham=document.querySelector('.hamburger');
    var srcLinks=document.querySelectorAll('.nav-links a, .navlinks a');
    if(!ham||!srcLinks.length)return;                           /* không có nav để nâng */

    var css=[
"@media(prefers-reduced-motion:no-preference){.hamburger span{transition:transform .3s ease,opacity .2s ease;}}",
".hamburger.is-open span:nth-child(1){transform:translateY(6.5px) rotate(45deg);}",
".hamburger.is-open span:nth-child(2){opacity:0;}",
".hamburger.is-open span:nth-child(3){transform:translateY(-6.5px) rotate(-45deg);}",
".pm-menu-overlay{position:fixed;inset:0;background:rgba(26,24,21,.28);backdrop-filter:blur(2px);-webkit-backdrop-filter:blur(2px);z-index:999;opacity:0;visibility:hidden;transition:opacity .4s ease,visibility .4s;}",
".pm-menu-overlay.open{opacity:1;visibility:visible;}",
".pm-mobile-menu{position:fixed;top:0;right:0;bottom:0;width:72%;max-width:340px;height:100vh;height:100dvh;background:rgba(244,240,232,.92);backdrop-filter:blur(22px) saturate(1.2);-webkit-backdrop-filter:blur(22px) saturate(1.2);border-left:1px solid rgba(157,93,56,.14);box-shadow:-18px 0 50px rgba(26,24,21,.16);z-index:1000;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;padding:0 0 0 40px;visibility:hidden;transform:translateX(100%);transition:transform .44s cubic-bezier(.22,.61,.36,1),visibility .44s;}",
".pm-mobile-menu.open{visibility:visible;transform:translateX(0);}",
".pm-mobile-menu a{font-family:'Fraunces',serif;font-size:25px;font-weight:300;color:var(--ink,#1a1815);text-decoration:none;letter-spacing:.2px;padding:15px 0;opacity:0;transform:translateX(18px);transition:opacity .5s ease,transform .5s cubic-bezier(.22,.61,.36,1),color .2s;}",
".pm-mobile-menu.open a{opacity:1;transform:translateX(0);}",
".pm-mobile-menu.open a:nth-of-type(1){transition-delay:.14s;}.pm-mobile-menu.open a:nth-of-type(2){transition-delay:.20s;}.pm-mobile-menu.open a:nth-of-type(3){transition-delay:.26s;}.pm-mobile-menu.open a:nth-of-type(4){transition-delay:.32s;}.pm-mobile-menu.open a:nth-of-type(5){transition-delay:.38s;}.pm-mobile-menu.open a:nth-of-type(6){transition-delay:.44s;}",
".pm-mobile-menu a:active,.pm-mobile-menu a:hover{color:var(--clay,#9d5d38);}",
".pm-mobile-close{position:fixed;top:20px;right:22px;width:42px;height:42px;font-size:26px;color:var(--ink,#1a1815);cursor:pointer;background:rgba(244,240,232,.6);border:1px solid rgba(157,93,56,.18);border-radius:50%;line-height:0;padding:0;z-index:1001;display:flex;align-items:center;justify-content:center;opacity:0;visibility:hidden;transition:opacity .4s ease .1s,visibility .4s;}",
".pm-mobile-close.open{opacity:1;visibility:visible;}"
    ].join("");
    var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

    /* thay hamburger để bỏ listener cũ (bật/tắt .nav-links) */
    var ham2=ham.cloneNode(true);ham.parentNode.replaceChild(ham2,ham);

    var ov=document.createElement('div');ov.className='pm-menu-overlay';ov.id='menuOverlay';
    var cl=document.createElement('button');cl.className='pm-mobile-close';cl.id='mobileClose';cl.setAttribute('aria-label',{vi:'Đóng',en:'Close',fr:'Fermer',zh:'关闭',ko:'닫기',ja:'閉じる'}[(document.documentElement.getAttribute('lang')||'vi').slice(0,2).toLowerCase()]||'Close');cl.textContent='×';
    var mm=document.createElement('div');mm.className='pm-mobile-menu';mm.id='mobileMenu';
    function closeMenu(){mm.classList.remove('open');ov.classList.remove('open');cl.classList.remove('open');ham2.classList.remove('is-open');document.body.style.overflow='';}
    function openMenu(){mm.classList.add('open');ov.classList.add('open');cl.classList.add('open');ham2.classList.add('is-open');document.body.style.overflow='hidden';}
    function toggle(){(mm.classList.contains('open')?closeMenu:openMenu)();}

    var seen={},n=0;
    for(var i=0;i<srcLinks.length&&n<6;i++){
      var a=srcLinks[i],href=a.getAttribute('href'),txt=(a.textContent||'').trim();
      if(!href||!txt)continue;var k=href+'|'+txt;if(seen[k])continue;seen[k]=1;n++;
      var na=document.createElement('a');na.setAttribute('href',href);na.textContent=txt;
      na.addEventListener('click',closeMenu);mm.appendChild(na);
    }

    document.body.appendChild(ov);document.body.appendChild(cl);document.body.appendChild(mm);
    ov.addEventListener('click',closeMenu);
    cl.addEventListener('click',closeMenu);
    ham2.addEventListener('click',function(e){e.preventDefault();toggle();});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&mm.classList.contains('open'))closeMenu();});
    if(typeof window.toggleMenu!=='function')window.toggleMenu=toggle;
  }catch(e){}
})();

/* NGHE BÀI (đọc audio) — dùng Web Speech API của trình duyệt, miễn phí, không backend.
   Chèn nút trầm ở đầu bài; đọc H1 + thân bài, giọng theo ngôn ngữ trang.
   Đọc theo từng câu (chunk) để tránh lỗi cắt của Chrome; có tạm dừng + đổi tốc độ. */
(function(){
  try{
    if(!('speechSynthesis' in window))return;                 /* trình duyệt không hỗ trợ → ẩn */
    var body=document.querySelector('.art-body')||document.querySelector('article')||document.querySelector('.idx-body');
    if(!body)return;
    if(document.getElementById('pm-audio'))return;
    var optout=document.querySelector('meta[name="pm-audio"]');
    if(optout&&optout.getAttribute('content')==='none')return;   /* trang cố ý không có nghe bài (vd Index: bảng số, đọc lên vô nghĩa) */

    var lang=(document.documentElement.getAttribute('lang')||'vi').slice(0,2).toLowerCase();
    if(lang!=='vi')return;                                     /* bài ngoại ngữ không cần voice */
    var L={
      vi:{play:'Nghe bài',pause:'Tạm dừng',reading:'Đang đọc',replay:'Nghe lại',unit:'phút',aria:'Nghe bài viết'},
      en:{play:'Listen',pause:'Pause',reading:'Playing',replay:'Replay',unit:'min',aria:'Listen to article'},
      fr:{play:'Écouter',pause:'Pause',reading:'Lecture',replay:'Réécouter',unit:'min',aria:'Écouter l’article'},
      zh:{play:'朗读',pause:'暂停',reading:'播放中',replay:'重听',unit:'分钟',aria:'朗读文章'},
      ko:{play:'듣기',pause:'일시정지',reading:'재생 중',replay:'다시 듣기',unit:'분',aria:'기사 듣기'},
      ja:{play:'記事を聴く',pause:'一時停止',reading:'再生中',replay:'もう一度',unit:'分',aria:'記事を聴く'}
    }[lang]||null;
    if(!L)L={play:'Nghe bài',pause:'Tạm dừng',reading:'Đang đọc',replay:'Nghe lại',unit:'phút',aria:'Nghe bài viết'};

    /* --- gom văn bản: H1 + các đoạn trong thân bài --- */
    var chunks=[];
    function pushText(t){
      t=(t||'').replace(/\s+/g,' ').trim(); if(!t)return;
      /* tách câu để mỗi utterance ngắn, đọc mượt + tránh lỗi cắt */
      var s=t.match(/[^.!?…。！？]+[.!?…。！？]*\s*/g)||[t];
      for(var i=0;i<s.length;i++){var c=s[i].trim(); if(c)chunks.push(c);}
    }
    var h1=document.querySelector('.art-header h1')||body.querySelector('h1')||document.querySelector('h1');
    if(h1)pushText(h1.textContent);
    var nodes=body.querySelectorAll('h2,h3,p,li,blockquote');
    for(var i=0;i<nodes.length;i++){
      var n=nodes[i];
      if(n.closest('.pm-endcontact,.art-breadcrumb,.pm-audio,.pm-toc,figure,[data-pm-weather]'))continue;   /* ô nhiệt độ không đọc (Chú chốt 3/12/2026) */
      if(n.tagName==='LI'&&n.querySelector('a'))continue;         /* bỏ list link "Đọc gì tiếp" */
      var t=(n.textContent||'').trim();
      if(!t||t==='Đọc gì tiếp:'||/^Đọc gì tiếp/i.test(t))continue;
      pushText(t);
    }
    if(chunks.length<2)return;

    /* ước lượng phút đọc (CJK tính theo ký tự vì không tách bằng dấu cách) */
    var mins;
    if(lang==='zh'||lang==='ja'||lang==='ko'){
      var ch=0; for(var w=0;w<chunks.length;w++)ch+=chunks[w].length;
      mins=Math.max(1,Math.round(ch/380));
    } else {
      var words=0; for(var w2=0;w2<chunks.length;w2++)words+=chunks[w2].split(/\s+/).length;
      mins=Math.max(1,Math.round(words/170));
    }

    /* --- CSS --- */
    var st=document.createElement('style');
    st.textContent=[
".pm-audio{display:inline-flex;align-items:center;gap:11px;margin:2px 0 26px;padding:7px 8px 7px 7px;border:1px solid var(--line,#e1d9c8);border-radius:999px;background:var(--card,#faf6ee);}",
".pm-audio-btn{flex:0 0 auto;width:38px;height:38px;border-radius:50%;border:none;cursor:pointer;background:var(--forest,#2f4034);display:flex;align-items:center;justify-content:center;transition:background .2s,transform .15s;padding:0;}",
".pm-audio-btn:hover{background:var(--forest-deep,#1e2a20);}",
".pm-audio-btn:active{transform:scale(.94);}",
".pm-audio-btn svg{width:15px;height:15px;display:block;fill:#f1ece2;}",
".pm-audio-lbl{font-size:13.5px;color:var(--ink,#1a1815);letter-spacing:.2px;font-weight:500;}",
".pm-audio-time{font-size:12px;color:var(--muted,#6e6759);}",
".pm-audio-speed{font-family:'Fraunces',serif;font-size:12.5px;color:var(--muted,#6e6759);background:none;border:1px solid var(--line,#e1d9c8);border-radius:20px;padding:4px 10px;margin-left:2px;margin-right:4px;cursor:pointer;transition:color .2s,border-color .2s;}",
".pm-audio-speed:hover{color:var(--clay,#9d5d38);border-color:var(--clay-soft,#bb8862);}",
".pm-audio.pm-on .pm-audio-lbl{color:var(--forest,#2f4034);}"
    ].join("");
    document.head.appendChild(st);

    /* --- UI --- */
    var ICON_PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>';
    var ICON_PAUSE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>';
    var wrap=document.createElement('div');
    wrap.className='pm-audio'; wrap.id='pm-audio'; wrap.setAttribute('role','group'); wrap.setAttribute('aria-label',L.aria);
    wrap.innerHTML=
      '<button class="pm-audio-btn" type="button" aria-label="'+L.play+'">'+ICON_PLAY+'</button>'+
      '<span class="pm-audio-lbl">'+L.play+'</span>'+
      '<span class="pm-audio-time">~'+mins+' '+L.unit+'</span>'+
      '<button class="pm-audio-speed" type="button" aria-label="Tốc độ đọc">1×</button>';
    body.insertBefore(wrap, body.firstChild);

    var btn=wrap.querySelector('.pm-audio-btn'),
        lbl=wrap.querySelector('.pm-audio-lbl'),
        spd=wrap.querySelector('.pm-audio-speed'),
        timeEl=wrap.querySelector('.pm-audio-time');
    var ICON_PLAY2=ICON_PLAY, ICON_PAUSE2=ICON_PAUSE;
    function setIcon(playing){ btn.innerHTML=playing?ICON_PAUSE2:ICON_PLAY2; }
    var rate=1;
    function cycleRate(){ rate=(rate===1)?1.25:(rate===1.25?1.5:1); spd.textContent=(rate===1?'1×':(rate===1.25?'1.25×':'1.5×')); return rate; }

    /* ƯU TIÊN MP3 giọng thật (khai báo bằng <meta name="pm-audio" content="/audio/slug.mp3">) */
    var mp3=(document.querySelector('meta[name="pm-audio"]')||{}).content||'';

    if(mp3){
      /* ---- CHẾ ĐỘ MP3: phát thật, chạy nền/màn hình khoá ----
         TẢI LƯỜI: KHÔNG tạo Audio lúc mở trang. Trước đây tạo sẵn với
         preload='metadata', nhưng Chromium vẫn kéo NGUYÊN file — đo thật
         4,5MB trên /vi-sao-nam-ban-nhieu-giao-dich, 3,5MB trên
         /truoc-khi-xuong-tien, kể cả với server có hỗ trợ Range.
         Nhãn "~N phút" vốn tính từ đếm chữ nên không cần MP3 để hiện.
         Chỉ dựng Audio ở lần bấm đầu. ĐỪNG đưa new Audio() ra ngoài lại. */
      var audio=null;
      function fmt(s){ if(!isFinite(s))return ''; s=Math.round(s); return Math.floor(s/60)+':'+('0'+(s%60)).slice(-2); }
      function ensureAudio(){
        if(audio)return audio;
        audio=new Audio(); audio.preload='metadata'; audio.src=mp3;
        audio.playbackRate=rate;
        audio.addEventListener('loadedmetadata',function(){ if(audio.duration)timeEl.textContent=fmt(audio.duration); });
        audio.addEventListener('timeupdate',function(){ if(audio.duration)timeEl.textContent=fmt(audio.duration-audio.currentTime); });
        audio.addEventListener('play',function(){ setIcon(true); lbl.textContent=L.reading; wrap.classList.add('pm-on'); });
        audio.addEventListener('pause',function(){ if(!audio.ended){ setIcon(false); lbl.textContent=L.pause; } });
        audio.addEventListener('ended',function(){ setIcon(false); wrap.classList.remove('pm-on'); lbl.textContent=L.replay; if(audio.duration)timeEl.textContent=fmt(audio.duration); });
        if('mediaSession' in navigator){
          try{
            navigator.mediaSession.metadata=new MediaMetadata({
              title:(h1?h1.textContent.trim():document.title),
              artist:'Đoàn Quốc Duyệt — Nam Ban Panorama',
              album:'Nam Ban Panorama'
            });
            navigator.mediaSession.setActionHandler('play',function(){ audio.play(); });
            navigator.mediaSession.setActionHandler('pause',function(){ audio.pause(); });
            navigator.mediaSession.setActionHandler('seekbackward',function(){ audio.currentTime=Math.max(0,audio.currentTime-15); });
            navigator.mediaSession.setActionHandler('seekforward',function(){ audio.currentTime=Math.min(audio.duration||1e9,audio.currentTime+15); });
          }catch(e){}
        }
        return audio;
      }
      btn.addEventListener('click',function(){ var a=ensureAudio(); if(a.paused){ if(a.ended)a.currentTime=0; a.play(); } else a.pause(); });
      spd.addEventListener('click',function(){ var r=cycleRate(); if(audio)audio.playbackRate=r; });
      return;
    }

    /* ---- CHẾ ĐỘ FALLBACK: giọng máy trình duyệt (Web Speech API) ---- */
    var synth=window.speechSynthesis;
    var state='idle', idx=0, voice=null, keepAlive=null;
    function pickVoice(){
      var vs=synth.getVoices()||[]; var cand=[];
      for(var i=0;i<vs.length;i++){ var vl=(vs[i].lang||'').toLowerCase().replace('_','-'); if(vl.indexOf(lang)===0)cand.push(vs[i]); }
      if(!cand.length)return null;
      function score(v){
        var n=((v.name||'')+' '+(v.voiceURI||'')).toLowerCase(), s=0;
        if(/male|\bnam\b|nathan|david|minh|quan|khanh|william|daniel|liam|george|thomas/.test(n))s+=3; /* gợi ý nam */
        if(/female|\bn[uữ]\b|linh|hoai|hoài|mai|\bthu\b|karen|samantha|victoria/.test(n))s-=2;         /* gợi ý nữ */
        if(/google|natural|enhanced|premium|neural|wavenet|siri/.test(n))s+=2;                          /* chất lượng cao */
        if(v.localService===false)s+=1;                                                                /* giọng cloud thường hay hơn */
        return s;
      }
      cand.sort(function(a,b){return score(b)-score(a);});
      return cand[0];
    }
    function speakNext(){
      if(idx>=chunks.length){ stopAll(true); return; }
      var text=chunks[idx];
      var u=new SpeechSynthesisUtterance(text);
      u.lang=document.documentElement.getAttribute('lang')||'vi';
      if(voice)u.voice=voice;
      u.rate=Math.max(0.5,rate*0.95);   /* chậm nhẹ cho êm */
      u.pitch=0.9;                        /* trầm hơn, bớt chát */
      var gap=/[.!?…。！？]$/.test(text)?260:480;   /* câu: nghỉ ngắn; tiêu đề: nghỉ dài hơn */
      u.onend=function(){ if(state==='playing'){ idx++; setTimeout(speakNext,gap); } };
      u.onerror=function(){ if(state==='playing'){ idx++; setTimeout(speakNext,gap); } };
      synth.speak(u);
    }
    function startKeepAlive(){ stopKeepAlive(); keepAlive=setInterval(function(){ if(state==='playing'&&synth.speaking){ synth.pause(); synth.resume(); } },9000); }
    function stopKeepAlive(){ if(keepAlive){clearInterval(keepAlive);keepAlive=null;} }
    function play(){ if(!voice)voice=pickVoice(); synth.cancel(); state='playing'; setIcon(true); lbl.textContent=L.reading; wrap.classList.add('pm-on'); speakNext(); startKeepAlive(); }
    function pause(){ state='paused'; try{synth.pause();}catch(e){} setIcon(false); lbl.textContent=L.pause; stopKeepAlive(); }
    function resume(){ state='playing'; setIcon(true); lbl.textContent=L.reading; try{synth.resume();}catch(e){} if(!synth.speaking)speakNext(); startKeepAlive(); }
    function stopAll(done){ state='idle'; stopKeepAlive(); try{synth.cancel();}catch(e){} setIcon(false); wrap.classList.remove('pm-on'); lbl.textContent=done?L.replay:L.play; if(done)idx=0; }
    btn.addEventListener('click',function(){
      if(state==='idle'){ idx=(lbl.textContent===L.replay)?0:idx; play(); }
      else if(state==='playing'){ pause(); }
      else { resume(); }
    });
    spd.addEventListener('click',function(){ cycleRate(); if(state==='playing'){ synth.cancel(); speakNext(); } });
    window.addEventListener('beforeunload',function(){ try{synth.cancel();}catch(e){} });
    if(synth.getVoices().length===0 && typeof synth.addEventListener==='function'){
      synth.addEventListener('voiceschanged',function(){ if(!voice)voice=pickVoice(); },{once:true});
    }
  }catch(e){}
})();

/* CHỐNG COPY CHỮ & LƯU HÌNH — mức vừa phải:
   chặn bôi đen/copy chữ + kéo/chuột phải/long-press lưu ảnh trên TOÀN site,
   NHƯNG CHỪA liên hệ (SĐT/email/Zalo ở footer, khối liên hệ cuối bài, trang Trao đổi)
   và các ô nhập form — để khách vẫn copy được số mà liên hệ (giữ phễu).
   Lưu ý: chỉ chặn người dùng phổ thông; KHÔNG ảnh hưởng Google/AI (đọc thẳng HTML nguồn). */
(function(){
  try{
    /* ── CHÌA KHOÁ CỦA CHÚ — mở khoá copy trên máy mình ──────────────────
       Thêm `?copy=1` vào cuối bất kỳ địa chỉ nào trên site → tắt lớp chặn,
       và NHỚ luôn trên máy đó, lần sau vào thẳng cũng copy được.
       Muốn bật chặn lại: `?copy=0`.
       Đây là công tắc tiện tay, KHÔNG phải bảo mật — chính lớp chặn dưới
       cũng chỉ ngăn người dùng phổ thông (mở nguồn HTML là đọc hết chữ,
       mở tab Network là tải hết ảnh). Nên đặt khoá dễ nhớ, đừng đặt khó. */
    var CKEY='pm-copy-ok';
    try{
      var q=location.search||'';
      if(q.indexOf('copy=1')>-1) localStorage.setItem(CKEY,'1');
      else if(q.indexOf('copy=0')>-1) localStorage.removeItem(CKEY);
      if(localStorage.getItem(CKEY)==='1') return;   /* đã mở khoá — không cài lớp chặn */
    }catch(e){}                                      /* localStorage lỗi → cứ chặn, an toàn hơn */

    var EXEMPT='input,textarea,select,[contenteditable="true"],.pm-selectable,'
      +'footer,footer *,.pm-endcontact,.pm-endcontact *,.contact,.contact *,'
      +'a[href^="tel:"],a[href^="mailto:"],a[href*="zalo"],a[href*="mail.google.com"]';
    function exempt(node){
      for(var el=node; el && el.nodeType; el=(el.parentElement||el.parentNode)){
        if(el.matches && el.matches(EXEMPT)) return true;
      }
      return false;
    }
    var css=
      'body{-webkit-user-select:none;-moz-user-select:none;-ms-user-select:none;user-select:none;}'
      +'img,figure,picture,svg,video{-webkit-user-drag:none;-khtml-user-drag:none;-moz-user-drag:none;-o-user-drag:none;user-drag:none;-webkit-touch-callout:none;}'
      +EXEMPT+'{-webkit-user-select:text!important;-moz-user-select:text!important;-ms-user-select:text!important;user-select:text!important;-webkit-touch-callout:default!important;}';
    var st=document.createElement('style'); st.id='pm-protect'; st.textContent=css;
    (document.head||document.documentElement).appendChild(st);

    document.addEventListener('contextmenu',function(e){
      var t=e.target;
      var onImg = t && (t.tagName==='IMG'||t.tagName==='VIDEO'||(t.closest&&t.closest('img,picture,video')));
      if(onImg) e.preventDefault();   /* chặn chuột phải trên ẢNH (không cho "lưu ảnh"); CHỮ vẫn mở menu để dịch */
    },{capture:true});
    document.addEventListener('dragstart',function(e){
      var t=e.target;
      if(t && (t.tagName==='IMG' || (t.closest && t.closest('img,figure,picture')))) e.preventDefault();
    },{capture:true});
    ['copy','cut'].forEach(function(ev){
      document.addEventListener(ev,function(e){
        var s=window.getSelection&&window.getSelection();
        var node=(s&&s.anchorNode)?s.anchorNode:e.target;
        if(!exempt(node)) e.preventDefault();
      },{capture:true});
    });
    document.addEventListener('keydown',function(e){
      var k=(e.key||'').toLowerCase();
      if((e.ctrlKey||e.metaKey)&&k==='s') e.preventDefault();   /* chặn lưu trang (kèm ảnh) */
    },{capture:true});
    function markImgs(){ var im=document.querySelectorAll('img'); for(var i=0;i<im.length;i++) im[i].setAttribute('draggable','false'); }
    if(document.readyState!=='loading') markImgs();
    else document.addEventListener('DOMContentLoaded',markImgs);
  }catch(e){}
})();

/* ── TÌM KIẾM — icon trên thanh menu (mọi trang) + ô mở sẵn trên TRANG CHỦ ──
   Chạy client-side, không backend. Index sinh bằng tools/gen-search-index.py,
   chỉ TẢI KHI người đọc mở ô tìm lần đầu — không ảnh hưởng tốc độ trang.
   Thẩm mỹ "im lặng mà sang": không viền, không nút, không badge, không đếm
   kết quả. Bỏ dấu khi so, nên gõ "ho bai cong" ra "hồ Bãi Công". */
(function(){
  try{
    if(document.getElementById('pm-search-style'))return;
    var IDX=null, LOADING=false, MAX=6;

    function fold(s){
      s=(s||'').toLowerCase().replace(/đ/g,'d');
      return s.normalize?s.normalize('NFD').replace(/[̀-ͯ]/g,''):s;
    }
    var WAIT=[];
    function load(cb){
      if(IDX){cb();return;}
      WAIT.push(cb);
      if(LOADING)return;
      LOADING=true;
      function done(d){ IDX=d; LOADING=false; var w=WAIT; WAIT=[]; w.forEach(function(f){ f(); }); }
      fetch('/search-index.json').then(function(r){return r.json();})
        .then(done).catch(function(){ done([]); });
    }
    /* Xếp hạng 5 bậc. Bậc "khớp TRỌN TỪ" là bậc quan trọng nhất: gõ "ho"
       phải ra "Hồ Thanh Trì" chứ không phải "Hợp tác" — vì bỏ dấu thì
       "hợp" thành "hop", mà "ho" là tiền tố của "hop". Đã vấp thật. */
    function words(s){ return s.split(/[^a-z0-9]+/); }
    /* Một chữ (hoặc một cụm dính liền): 5 bậc, khớp trọn một từ trong tiêu
       đề đứng đầu. Đây là bản đã tinh, đừng đụng — xem CLAUDE.md §3. */
    function searchOne(f,out){
      for(var i=0;i<IDX.length;i++){
        var x=IDX[i], sc, w=words(x.ft);
        if(w.indexOf(f)>-1) sc=0;                        /* trọn một từ trong tiêu đề */
        else if(x.ft.indexOf(f)===0) sc=1;               /* mở đầu tiêu đề */
        else if(w.some(function(t){return t.indexOf(f)===0;})) sc=2;  /* đầu một từ */
        else if(x.ft.indexOf(f)>-1) sc=3;                /* giữa từ trong tiêu đề */
        else if(x.f.indexOf(f)>-1) sc=4;                 /* mô tả hoặc từ khoá */
        else continue;
        out.push([sc,x.t.length,x]);
      }
    }

    /* Nhiều chữ: MỌI chữ phải có mặt, không cần dính liền. Không có nhánh
       này thì gõ "chi phí tách thửa" ra 0 kết quả — dù bài tách thửa nhắc
       cụm đó 16 lần — vì bản cũ chỉ dò nguyên cụm làm chuỗi con. Người ta
       gõ ba bốn chữ là chuyện thường, trượt sạch là hỏng đúng lúc cần nhất.
       Xếp: nguyên cụm trong tiêu đề → nguyên cụm ở mô tả → càng nhiều chữ
       rơi vào tiêu đề càng lên trên. */
    function searchMany(f,toks,out){
      for(var i=0;i<IDX.length;i++){
        var x=IDX[i], k, hitAll=true, nTitle=0;
        for(k=0;k<toks.length;k++){
          if(x.f.indexOf(toks[k])<0){ hitAll=false; break; }
          if(x.ft.indexOf(toks[k])>-1) nTitle++;
        }
        if(!hitAll) continue;
        var sc = x.ft.indexOf(f)>-1 ? 0
               : x.f.indexOf(f)>-1  ? 1
               : 2 + (toks.length-nTitle);   /* thiếu chữ nào ở tiêu đề thì tụt bấy nhiêu */
        out.push([sc,x.t.length,x]);
      }
    }

    function search(q){
      if(!IDX||!IDX.length)return [];
      var f=fold(q).replace(/\s+/g,' ').replace(/^ | $/g,''), out=[];
      if(!f) return [];
      var toks=f.split(' ').filter(function(t){return t;});
      if(toks.length<2) searchOne(f,out); else searchMany(f,toks,out);
      out.sort(function(a,b){return a[0]-b[0]||a[1]-b[1];});
      return out.slice(0,MAX).map(function(r){return r[2];});
    }

    var st=document.createElement('style');
    st.id='pm-search-style';
    st.textContent=
      /* icon trên nav */
      '.pm-sbtn{background:none;border:0;padding:0 2px;cursor:pointer;color:inherit;opacity:.72;'+
      'display:inline-flex;align-items:center;justify-content:center;transition:opacity .25s;line-height:0;'+
      'min-width:24px;min-height:24px;}'+
      '.pm-sbtn:hover{opacity:1;}'+
      '.mobile-menu .pm-sbtn{padding:15px 0;opacity:.85;}'+
      /* vùng chạm tối thiểu 24×24 (WCAG 2.2 AA) — lớp phủ vô hình, KHÔNG đổi hình thức chữ */
      '.l10n a,.mobile-lang a{position:relative;}'+
      '.l10n a::after,.mobile-lang a::after{content:"";position:absolute;left:-5px;right:-5px;'+
      'top:50%;transform:translateY(-50%);height:24px;}'+
      /* lớp phủ */
      '.pm-sov{position:fixed;inset:0;z-index:1200;display:none;background:rgba(241,236,226,.92);'+
      '-webkit-backdrop-filter:blur(18px) saturate(1.15);backdrop-filter:blur(18px) saturate(1.15);}'+
      '.pm-sov.on{display:block;overflow-y:auto;overscroll-behavior:contain;}'+
      '.pm-sbox{max-width:640px;margin:0 auto;padding:14vh 28px 0;}'+
      '.pm-sin{width:100%;background:none;border:0;border-bottom:1px solid var(--line,#e1d9c8);'+
      "font-family:'Fraunces',serif;font-weight:300;font-size:28px;color:var(--ink,#1a1815);"+
      'padding:0 0 14px;outline:none;letter-spacing:.2px;}'+
      '.pm-sin::placeholder{color:var(--stone,#a79c87);}'+
      '.pm-sres{margin-top:26px;}'+
      '.pm-sres a{display:block;text-decoration:none;padding:13px 0;border-bottom:1px solid var(--line,#e1d9c8);}'+
      '.pm-sres a:last-child{border-bottom:0;}'+
      ".pm-sres .pm-st{font-family:'Fraunces',serif;font-size:17px;font-weight:400;color:var(--ink,#1a1815);"+
      'line-height:1.45;letter-spacing:.1px;transition:color .2s;}'+
      '.pm-sres a:hover .pm-st{color:var(--clay-text,#9a5b37);}'+
      '.pm-sres .pm-sd{font-size:13px;color:var(--muted,#6e6759);line-height:1.55;margin-top:4px;'+
      'overflow:hidden;display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;}'+
      '.pm-sres .pm-sh{font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;'+
      'color:var(--stone-text,#726a5c);margin-bottom:3px;}'+
      '.pm-snone{font-size:14px;color:var(--muted,#6e6759);padding:16px 0;letter-spacing:.2px;}'+
      '.pm-shint{font-size:11.5px;color:var(--stone,#a79c87);letter-spacing:.4px;margin-top:22px;}'+
      '.pm-sclose{position:fixed;top:20px;right:24px;width:40px;height:40px;border:0;background:none;'+
      'font-size:26px;line-height:0;color:var(--ink,#1a1815);cursor:pointer;opacity:.6;transition:opacity .2s;}'+
      '.pm-sclose:hover{opacity:1;}'+
      /* ô mở sẵn — CHỈ trang chủ */
      '.pm-shome{max-width:520px;margin:0 auto;position:relative;}'+'.pm-shome .pm-sin{font-size:19px;padding-bottom:11px;padding-left:28px;border-bottom-color:var(--stone,#a79c87);}'+'.pm-shome .pm-sic{position:absolute;left:2px;top:6px;color:var(--stone-text,#726a5c);opacity:.8;pointer-events:none;line-height:0;}'+'.pm-shome .pm-sin:focus{border-bottom-color:var(--clay-soft,#bb8862);}'+
      '.pm-shome .pm-sres{position:absolute;left:0;right:0;top:100%;margin-top:6px;z-index:60;'+
      'background:var(--card,#faf6ee);border:1px solid var(--line,#e1d9c8);border-radius:2px;'+
      'padding:4px 18px;box-shadow:0 14px 40px rgba(26,24,21,.09);display:none;}'+
      '.pm-shome .pm-sres.on{display:block;}'+
      /* thẻ "Trả lời nhanh" (ô tìm kiếm + ô hỏi /hoi-nhanh) — chữ là chính, không khung màu, không icon */
      '.pm-ans{padding:6px 0 18px;border-bottom:1px solid var(--line,#e1d9c8);}'+
      '.pm-ans-k{font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;color:var(--stone-text,#726a5c);margin-bottom:7px;}'+
      ".pm-ans-q{font-family:'Fraunces',serif;font-style:italic;font-size:18px;line-height:1.4;color:var(--forest-deep,#1e2a20);"+
      'margin-bottom:8px;text-wrap:balance;}'+
      '.pm-ans-a{font-size:15px;font-weight:400;line-height:1.65;color:var(--ink,#1a1815);margin:0 0 10px;text-wrap:pretty;'+
      'display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden;}'+
      '.pm-ans-a.full{display:block;-webkit-line-clamp:unset;overflow:visible;}'+
      '.pm-ans-more{display:block;background:none;border:0;padding:2px 0;margin:-4px 0 10px;min-height:28px;font:inherit;font-size:13px;'+
      'color:var(--muted,#6e6759);cursor:pointer;text-decoration:underline;text-decoration-color:var(--line,#e1d9c8);text-underline-offset:4px;}'+
      '.pm-sres .pm-ans a.pm-ans-l,.pm-ans a.pm-ans-l{display:inline;padding:0 0 1px;font-size:14.5px;font-weight:400;color:var(--forest,#2f4034);'+
      'text-decoration:none;border-bottom:1px solid var(--clay-soft,#bb8862);line-height:1.6;}'+
      '.pm-ans a.pm-ans-l:hover{border-bottom-color:var(--forest,#2f4034);}'+
      '.pm-slab{font-size:10.5px;letter-spacing:1.6px;text-transform:uppercase;color:var(--stone-text,#726a5c);margin:18px 0 0;}'+
      /* ô hỏi đầu /hoi-nhanh */
      '.pm-ask-f{display:flex;gap:8px;}'+
      '.pm-ask-in{flex:1;min-width:0;font:inherit;font-size:16px;font-weight:400;padding:12px 18px;border:1px solid var(--stone,#a79c87);'+
      'border-radius:999px;background:var(--card,#faf6ee);color:var(--ink,#1a1815);}'+
      '.pm-ask-in::placeholder{color:var(--stone-text,#726a5c);}'+
      '.pm-ask-in:focus{outline:2px solid var(--forest,#2f4034);outline-offset:1px;}'+
      '.pm-ask-f button{font:inherit;font-size:15px;font-weight:500;padding:0 22px;border:0;border-radius:999px;background:var(--forest,#2f4034);'+
      'color:#f1ece2;cursor:pointer;min-height:46px;}'+
      '.pm-ask-f button:hover{background:var(--forest-deep,#1e2a20);}'+
      '.pm-ask-note{font-size:12.5px;color:var(--muted,#6e6759);margin:8px 0 0 18px;line-height:1.55;text-wrap:pretty;}'+
      '.pm-ask-note a{color:var(--forest,#2f4034);}'+
      '.pm-ask-out:not(:empty){margin-top:22px;}'+
      '.pm-ask-out .pm-ans-note,.pm-ask-out>.pm-ask-note{margin-left:0;}'+
      '.pm-ask-more button{display:block;width:100%;text-align:left;font:inherit;font-size:15px;font-weight:400;color:var(--forest,#2f4034);'+
      'background:none;border:0;border-bottom:1px solid var(--line,#e1d9c8);padding:11px 0;cursor:pointer;min-height:44px;line-height:1.45;}'+
      '.pm-ask-more button span{display:block;font-size:12.5px;color:var(--muted,#6e6759);font-weight:300;margin-top:2px;}'+
      '@media(max-width:600px){.pm-sbox{padding-top:9vh;}.pm-sin{font-size:22px;}.pm-ans-q{font-size:17px;}}';
    document.head.appendChild(st);

    var ICON='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '+
      'stroke-width="1.6" stroke-linecap="round" aria-hidden="true">'+
      '<circle cx="11" cy="11" r="7"></circle><line x1="16.2" y1="16.2" x2="21" y2="21"></line></svg>';

    /* ── HỎI–ĐÁP (19/11/2026): gõ thành câu hỏi thì có thẻ "Trả lời nhanh" đứng trên danh sách bài.
       Bot không dùng AI: chat-bot.js so câu hỏi với chat-index.json rồi trả NGUYÊN VĂN câu trả lời đã có
       trên web, kèm link bài. Hai file chỉ tải khi người đọc mở ô tìm (hoặc ô hỏi ở /hoi-nhanh).
       Không khớp đủ chắc thì KHÔNG hiện thẻ — chỉ còn danh sách bài như cũ. Câu hỏi không gửi đi đâu. */
    var WK=null, WKP=null, WKFAIL=0, ASKN=0, PEND={}, BOTV='20261119';
    /* Bot chạy NỀN (Web Worker): dựng kho và chấm câu ngoài luồng chính nên gõ không khựng, kể cả máy yếu. */
    function loadBot(){
      if(WKP) return WKP;
      if(WKFAIL>1||typeof Worker==='undefined') return Promise.resolve(false);
      WKP=new Promise(function(ok){
        try{
          WK=new Worker('/chat-bot.js?v='+BOTV);
          WK.onmessage=function(e){
            var m=e.data||{};
            if(m.type==='ready') ok(true);
            else if(m.type==='fail') ok(false);
            else if(m.type==='ans'&&PEND[m.id]){ PEND[m.id](m); delete PEND[m.id]; }
          };
          WK.onerror=function(){ ok(false); };
          WK.postMessage({type:'load',url:'/chat-index.json?v='+BOTV});
        }catch(e){ ok(false); }
      }).then(function(r){ if(!r){ WKFAIL++; WKP=null; try{WK&&WK.terminate();}catch(e){} WK=null; } return r; });
      return WKP;
    }
    function askBot(q){
      return loadBot().then(function(ok){
        if(!ok) return null;
        return new Promise(function(res){ var id=++ASKN; PEND[id]=res; WK.postMessage({type:'ask',id:id,q:q}); });
      });
    }
    function esc(t){ return String(t).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;'); }
    /* Link tới đúng câu trong bài: mục bài có #neo; câu hỏi–đáp dùng text fragment (#:~:text=) để trình duyệt
       cuộn tới và tô câu đó — trình duyệt không hỗ trợ thì chỉ mở đầu bài, không hỏng gì. */
    function ansHref(d){
      if(d.k!==0) return d.u;
      var t=d.q.replace(/[?？]\s*$/,'').split(/\s+/).slice(0,8).join(' ');
      return d.p+'#:~:text='+encodeURIComponent(t).replace(/-/g,'%2D');
    }
    function cardHTML(d){
      return '<div class="pm-ans"><div class="pm-ans-k">'+(d.k===2?'Tin mới':'Trả lời nhanh')+'</div>'+
        '<div class="pm-ans-q">'+esc(d.q)+'</div>'+
        '<p class="pm-ans-a">'+esc(d.a)+'</p>'+
        '<a class="pm-ans-l" href="'+esc(ansHref(d))+'">'+(d.k===2?'Đọc tin trong bài: ':'Đọc trong bài: ')+esc(d.t)+'&nbsp;→</a></div>';
    }
    /* Câu trả lời dài thì gập còn 5 dòng, có nút mở — chỉ hiện nút khi thật sự bị gập. */
    function fitCards(box){
      var as=box.querySelectorAll('.pm-ans-a');
      for(var i=0;i<as.length;i++){
        var a=as[i];
        if(a.scrollHeight>a.clientHeight+2&&!a.nextElementSibling.classList.contains('pm-ans-more')){
          var b=document.createElement('button'); b.type='button'; b.className='pm-ans-more'; b.textContent='Đọc hết câu trả lời';
          b.addEventListener('click',(function(a,b){return function(e){e.stopPropagation();a.classList.add('full');b.remove();};})(a,b));
          a.parentNode.insertBefore(b,a.nextSibling);
        }
      }
    }
    function track(o){ try{ if(typeof gtag==='function') gtag('event','hoi_dap',o); }catch(e){} }

    function render(box, list, q, ans){
      if(!q||q.length<2){ box.innerHTML=''; box.classList.remove('on'); return; }
      var card=(ans&&ans.question&&ans.ok&&ans.top)?cardHTML(ans.top.d):'';
      if(!list.length&&!card){
        box.innerHTML='<p class="pm-snone">Chưa có bài nào về chuyện này.</p>';
        box.classList.add('on'); return;
      }
      if(card){
        /* có thẻ trả lời: "Bài liên quan" lấy trước các bài bot xếp gần nhất (đúng ý câu hỏi hơn dò chữ),
           rồi tới kết quả dò chữ; bỏ bài đã dẫn trong thẻ; tối đa 4 */
        var by={}, seen={}, rel=[]; for(var k=0;k<IDX.length;k++) by['/'+IDX[k].s]=IDX[k];
        seen[ans.top.d.p]=1;
        (ans.more||[]).map(function(m){return by[m.d.p];}).concat(list).forEach(function(x){
          if(x&&!seen['/'+x.s]&&rel.length<4){ seen['/'+x.s]=1; rel.push(x); }
        });
        list=rel;
      }
      var h=card;
      if(card&&list.length) h+='<div class="pm-slab">Bài liên quan</div>';
      for(var i=0;i<list.length;i++){
        var x=list[i];
        h+='<a href="/'+x.s+'">'+
           (x.h?'<div class="pm-sh">'+x.h+'</div>':'')+
           '<div class="pm-st">'+x.t+'</div>'+
           (x.d?'<div class="pm-sd">'+x.d+'</div>':'')+
           '</a>';
      }
      box.innerHTML=h; box.classList.add('on');
      if(card){
        fitCards(box);
        var l=box.querySelector('.pm-ans-l');
        if(l) l.addEventListener('click',function(){ track({noi:'tim_kiem',hanh_dong:'bam_tra_loi'}); });
      }
    }
    /* Gõ tới đâu tìm tới đó (chờ 90 ms cho ngón tay nghỉ). Câu từ hai chữ trở lên thì hỏi thêm bot nền,
       chờ tối đa 450 ms để thẻ trả lời và danh sách bài hiện cùng lúc; bot về muộn thì chèn thẻ khi về. */
    function live(inp, box){
      var tm=null, seq=0;
      function go(){
        var my=++seq;
        load(function(){
          var q=inp.value.trim(), list=search(q);
          if(my!==seq) return;
          if(q.split(/\s+/).length<2){ render(box,list,q,null); return; }
          var got=false, t=setTimeout(function(){ if(!got&&my===seq) render(box,list,q,null); },450);
          askBot(q).then(function(m){
            got=true; clearTimeout(t);
            if(my===seq&&inp.value.trim()===q) render(box,list,q,m);
          });
        });
      }
      inp.addEventListener('input',function(){ clearTimeout(tm); tm=setTimeout(go,90); });
      return go;
    }

    /* ── lớp phủ (mở từ icon trên thanh menu) ── */
    var ov=document.createElement('div');
    ov.className='pm-sov';
    ov.innerHTML='<button class="pm-sclose" aria-label="Đóng tìm kiếm">×</button>'+
      '<div class="pm-sbox"><input class="pm-sin" type="text" autocomplete="off" spellcheck="false" enterkeyhint="search" '+
      'aria-label="Tìm hoặc hỏi trong Nam Ban Panorama" placeholder="Tìm bài, hoặc hỏi một câu…">'+
      '<div class="pm-sres" aria-live="polite"></div>'+
      '<p class="pm-shint">Gõ vài chữ để tìm bài, gõ cả câu để hỏi. Không dấu cũng&nbsp;được.</p></div>';
    document.body.appendChild(ov);
    var oin=ov.querySelector('.pm-sin'), ores=ov.querySelector('.pm-sres');
    var ogo=live(oin,ores);

    function openOv(){
      ov.classList.add('on');
      document.body.style.overflow='hidden';
      loadBot();
      if(oin.value)ogo();
      setTimeout(function(){oin.focus();},40);
    }
    function closeOv(){
      ov.classList.remove('on');
      document.body.style.overflow='';
      oin.value=''; ores.innerHTML=''; ores.classList.remove('on');
    }
    ov.querySelector('.pm-sclose').addEventListener('click',closeOv);
    ov.addEventListener('click',function(e){ if(e.target===ov)closeOv(); });
    oin.addEventListener('keydown',function(e){
      if(e.key==='Enter'){ var a=ores.querySelector('a'); if(a){ e.preventDefault(); location.href=a.getAttribute('href'); } }
    });
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&ov.classList.contains('on')){ closeOv(); return; }
      /* phím "/" mở nhanh — trừ khi đang gõ trong ô nhập nào đó */
      if(e.key==='/'&&!ov.classList.contains('on')){
        var t=e.target, tag=(t&&t.tagName||'').toLowerCase();
        if(tag==='input'||tag==='textarea'||(t&&t.isContentEditable))return;
        e.preventDefault(); openOv();
      }
    });

    /* ── icon vào thanh menu: navlinks (PC) + mobile-menu ── */
    function addBtn(parent, before){
      var b=document.createElement('button');
      b.className='pm-sbtn'; b.type='button';
      b.setAttribute('aria-label','Tìm kiếm');
      b.innerHTML=ICON;
      b.addEventListener('click',function(ev){
        ev.preventDefault();
        var mm=document.getElementById('mobileMenu');
        if(mm&&mm.classList.contains('open')&&typeof toggleMenu==='function')toggleMenu();
        openOv();
      });
      if(before)parent.insertBefore(b,before); else parent.appendChild(b);
    }
    var nl=document.querySelector('.navlinks')||document.querySelector('.nav-links');
    if(nl)addBtn(nl, nl.querySelector('.langsw'));
    var mm=document.getElementById('mobileMenu');
    if(mm)addBtn(mm, mm.querySelector('.mobile-lang'));

    /* ── ô mở sẵn: CHỈ trang chủ, chèn vào chỗ đánh dấu #pm-home-search ── */
    var slot=document.getElementById('pm-home-search');
    if(slot){
      var w=document.createElement('div');
      w.className='pm-shome';
      w.innerHTML='<span class="pm-sic">'+ICON+'</span>'+
        '<input class="pm-sin" type="text" autocomplete="off" spellcheck="false" enterkeyhint="search" '+
        'aria-label="Tìm hoặc hỏi trong Nam Ban Panorama" placeholder="Tìm một khu, một hồ, một câu hỏi…">'+
        '<div class="pm-sres" aria-live="polite"></div>';
      slot.appendChild(w);
      var hin=w.querySelector('.pm-sin'), hres=w.querySelector('.pm-sres');
      live(hin,hres);
      hin.addEventListener('focus',function(){ load(function(){}); loadBot(); });
      document.addEventListener('click',function(e){
        if(!w.contains(e.target)){ hres.classList.remove('on'); }
        else if(hin.value.trim().length>1){ hres.classList.add('on'); }
      });
      hin.addEventListener('keydown',function(e){
        if(e.key==='Escape'){ hin.value=''; hres.innerHTML=''; hres.classList.remove('on'); hin.blur(); }
        if(e.key==='Enter'){ var a=hres.querySelector('a'); if(a)location.href=a.getAttribute('href'); }
      });
    }

    /* ── ô hỏi ở đầu /hoi-nhanh: chèn vào chỗ đánh dấu #pm-ask (chỗ giữ sẵn chiều cao, không xô trang) ──
       Hỏi bằng Enter hoặc nút. Mỗi lần một câu trả lời (không dồn thành chuỗi chat), kèm tối đa ba câu gần giống. */
    var askSlot=document.getElementById('pm-ask');
    if(askSlot){
      askSlot.innerHTML='<form class="pm-ask-f" role="search" autocomplete="off">'+
        '<input class="pm-ask-in" type="text" maxlength="200" enterkeyhint="send" aria-label="Hỏi một câu về Nam Ban" '+
        'placeholder="Hỏi một câu về Nam Ban…"><button type="submit">Hỏi</button></form>'+
        '<p class="pm-ask-note">Trả lời lấy nguyên văn từ các bài trên web, không do AI viết. Câu hỏi không được&nbsp;lưu.</p>'+
        '<div class="pm-ask-out" aria-live="polite"></div>';
      var af=askSlot.querySelector('form'), ain=askSlot.querySelector('.pm-ask-in'), aout=askSlot.querySelector('.pm-ask-out');
      ain.addEventListener('focus',function(){ loadBot(); },{once:true});
      function moreList(items,label){
        if(!items.length) return '';
        var h='<div class="pm-ask-more"><div class="pm-slab">'+label+'</div>';
        items.forEach(function(m,i){ h+='<button type="button" data-i="'+i+'">'+esc(m.d.q)+'<span>'+esc(m.d.t)+'</span></button>'; });
        return h+'</div>';
      }
      function show(top,more,ok){
        var h=ok?cardHTML(top.d):'<div class="pm-ans"><div class="pm-ans-k">Chưa có trong bài</div>'+
          '<div class="pm-ans-q">Nam Ban Panorama chưa có bài trả lời đúng câu&nbsp;này.</div></div>';
        h+=moreList(more,ok?'Câu gần giống':'Có thể gần với');
        if(!ok) h+='<p class="pm-ask-note">Cần người ở Nam Ban trả lời thì nhắn qua trang <a href="/trao-doi">Trao đổi</a>.</p>';
        aout.innerHTML=h; fitCards(aout);
        var bs=aout.querySelectorAll('.pm-ask-more button');
        for(var i=0;i<bs.length;i++) bs[i].addEventListener('click',function(){
          var m=more[+this.getAttribute('data-i')], rest=more.filter(function(x){return x!==m;});
          show(m,rest,true); aout.scrollIntoView({behavior:'smooth',block:'nearest'});
        });
      }
      af.addEventListener('submit',function(e){
        e.preventDefault();
        var q=ain.value.trim(); if(!q) return;
        aout.innerHTML='<p class="pm-ask-note">Đang tìm trong các bài…</p>';
        askBot(q).then(function(r){
          if(!r){ aout.innerHTML='<p class="pm-ask-note">Chưa tải được dữ liệu, thử lại sau ít phút.</p>'; return; }
          /* chưa đủ chắc để trả lời thẳng: vẫn gợi tối đa ba câu có sẵn còn khớp phần lớn ý (câu lạc đề thì không gợi) */
          var more=(r.ok?r.more:(r.top?[r.top]:[]).concat(r.more||[]).filter(function(m){return m.cov>=0.3||m.dcov>=0.6;}).slice(0,3));
          show(r.top,more,r.ok);
          track({noi:'hoi_nhanh',ket_qua:r.ok?'co':'chua_co'});
          if(window.matchMedia&&window.matchMedia('(max-width:600px)').matches) ain.blur();
        });
      });
    }
  }catch(e){}
})();

/* SPECULATION RULES — tải trước trang kế khi người đọc rê chuột/chạm vào link.
   Dùng PREFETCH chứ KHÔNG dùng prerender: prerender chạy luôn cả JS của trang
   đích nên vừa tốn dữ liệu (khách 4G) vừa dễ làm GA4 đếm lệch. prefetch lấy
   sẵn HTML thôi — đã gần hết phần lợi về tốc độ, gần hết phần rủi ro.
   eagerness "moderate" = chỉ lấy khi rê/chạm, không lấy bừa mọi link trên trang.
   Loại trừ: link ngoài, tel/mailto/zalo, và ?copy= (chìa của Chú). */
(function(){
  try{
    if(!HTMLScriptElement.supports||!HTMLScriptElement.supports('speculationrules'))return;
    if(document.querySelector('script[type="speculationrules"]'))return;
    var rules={prefetch:[{
      source:"document",
      where:{and:[
        {href_matches:"/*"},
        {not:{href_matches:"/*\\?*"}},
        {not:{selector_matches:"a[rel~=nofollow]"}},
        {not:{selector_matches:"[target=_blank]"}}
      ]},
      eagerness:"moderate"
    }]};
    var sc=document.createElement('script');
    sc.type='speculationrules';
    sc.textContent=JSON.stringify(rules);
    document.head.appendChild(sc);
  }catch(e){}
})();

/* ── NHIỆT ĐỘ LÚC NÀY (Chú hỏi 3/12/2026; Chú chốt cùng ngày: bỏ chữ "Nam Ban lúc này", bỏ chữ tả trời — chỉ biểu tượng ngày/đêm,
   nắng/mây/mưa/dông + số độ) — chỉ chạy khi trang có [data-pm-weather]:
   "pill" = ô nhỏ góc phải hero trang chủ (đặt tuyệt đối, không xô trang) · "box" = khung dưới ô trả lời nhanh /khi-hau-nam-ban.
   Số lấy từ Open-Meteo (miễn phí, không khoá) ngay trên máy người đọc, toạ độ trung tâm xã (11.8406, 108.3356 — giống places.json),
   lưu 20 phút trong localStorage. Lỗi mạng / quá 6 giây → ẩn. data-nosnippet để Google không đưa một nhiệt độ nhất thời vào đoạn trích.
   Biểu tượng tự vẽ (nét 1.5, màu forest), không emoji. Không đọc thành tiếng: aria-hidden, bộ đọc bài bỏ qua [data-pm-weather] (Chú chốt 3/12/2026). ── */
(function(){
  try{
    var slots=document.querySelectorAll('[data-pm-weather]');
    if(!slots.length || !window.fetch) return;
    var LAT=11.8406, LON=108.3356, KEY='pm-wx2', TTL=20*60*1000;
    var CLOUD_LO='<path d="M7 19h10.2a3.8 3.8 0 0 0 .3-7.6 5.6 5.6 0 0 0-10.8 1.3A3.2 3.2 0 0 0 7 19z"/>',
        CLOUD_HI='<path d="M7 14.5h10.2a3.8 3.8 0 0 0 .3-7.6 5.6 5.6 0 0 0-10.8 1.3A3.2 3.2 0 0 0 7 14.5z"/>',
        SMALL_CLOUD='<path d="M10 20h7.6a3 3 0 0 0 .2-6 4.4 4.4 0 0 0-8.5 1 2.5 2.5 0 0 0 .7 5z"/>';
    var ICON={
      sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2.6v2.1M12 19.3v2.1M2.6 12h2.1M19.3 12h2.1M5.4 5.4l1.5 1.5M17.1 17.1l1.5 1.5M5.4 18.6l1.5-1.5M17.1 6.9l1.5-1.5"/>',
      moon:'<path d="M19.6 14.7A7.9 7.9 0 0 1 9.3 4.4a7.9 7.9 0 1 0 10.3 10.3z"/>',
      sunCloud:'<circle cx="8" cy="8.5" r="3"/><path d="M8 3v1.3M2.5 8.5h1.3M4.1 4.6l.9.9M11.9 4.6l-.9.9"/>'+SMALL_CLOUD,
      moonCloud:'<path d="M12.4 10.6A4.6 4.6 0 0 1 6.4 4.6a4.6 4.6 0 1 0 6 6z"/>'+SMALL_CLOUD,
      cloud:CLOUD_LO,
      fog:CLOUD_HI+'<path d="M5 18h14M7.5 21h9"/>',
      rain:CLOUD_HI+'<path d="M9 17.5l-1 2.7M13 17.5l-1 2.7M17 17.5l-1 2.7"/>',
      storm:CLOUD_HI+'<path d="M12.6 15.6l-2.1 3.3h3l-2.1 3.3"/>'
    };
    function kind(code, day){
      if(code===0||code===1) return {i: day?'sun':'moon', t: day?'trời nắng':'trời quang'};
      if(code===2) return {i: day?'sunCloud':'moonCloud', t:'có mây'};
      if(code===45||code===48) return {i:'fog', t:'có sương mù'};
      if(code>=95) return {i:'storm', t:'có dông'};
      if((code>=51&&code<=67)||(code>=80&&code<=82)) return {i:'rain', t:'có mưa'};
      return {i:'cloud', t:'nhiều mây'};
    }
    function svg(name){
      return '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+ICON[name]+'</svg>';
    }
    var css='.pm-wx-pill{position:absolute;z-index:3;top:16px;right:max(16px,calc((100% - 1120px)/2));display:flex;align-items:center;gap:7px;'+
      'padding:5px 12px 5px 10px;border-radius:999px;background:rgba(241,236,226,.8);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);'+
      'border:1px solid rgba(47,64,52,.18);color:#1a1815;white-space:nowrap;opacity:0;transition:opacity .6s ease;pointer-events:none;}'+
      '.pm-wx-pill.on{opacity:1;}.pm-wx-pill .ic{width:19px;height:19px;color:#2f4034;flex:none;}'+
      '.pm-wx-pill b{font-family:Fraunces,serif;font-weight:400;font-size:15px;line-height:1;}'+
      '@media(max-width:600px){.pm-wx-pill{top:12px;right:14px;padding:4px 11px 4px 9px;}.pm-wx-pill .ic{width:18px;height:18px;}.pm-wx-pill b{font-size:14.5px;}}'+
      '.pm-wx-box{min-height:120px;margin:4px 0 30px;padding:14px 18px;border-left:2px solid #2f4034;background:#faf6ee;'+
      'font-family:"Be Vietnam Pro",sans-serif;opacity:0;transition:opacity .5s ease;box-sizing:border-box;}'+
      '.pm-wx-box.on{opacity:1;}.pm-wx-box .k{display:block;font-size:10.5px;letter-spacing:2px;text-transform:uppercase;color:#2f4034;font-weight:500;margin-bottom:6px;}'+
      '.pm-wx-box .v{display:flex;align-items:center;gap:10px;font-family:Fraunces,serif;font-size:19px;line-height:1.35;color:#1a1815;}'+
      '.pm-wx-box .v .ic{width:24px;height:24px;color:#2f4034;flex:none;}.pm-wx-box .v .h{font-family:"Be Vietnam Pro",sans-serif;font-size:13px;color:#6e6759;}'+
      '.pm-wx-box .n{display:block;font-size:12px;line-height:1.55;color:#6e6759;margin-top:6px;text-wrap:pretty;}'+
      '@media(max-width:600px){.pm-wx-box{min-height:128px;}}@media(max-width:370px){.pm-wx-box{min-height:138px;}}';
    var st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
    function hhmm(t){ var m=/T(\d{2}):(\d{2})/.exec(t||''); return m? (m[1]+':'+m[2]) : ''; }
    function render(d){
      var k=kind(d.code, d.day!==0), at=hhmm(d.time);
      for(var i=0;i<slots.length;i++){
        var el=slots[i], type=el.getAttribute('data-pm-weather');
        el.setAttribute('aria-hidden','true');   /* Chú chốt 3/12/2026: audio / trình đọc màn hình không đọc nhiệt độ */
        if(type==='box'){
          el.innerHTML='<span class="k">Lúc này ở trung tâm Nam Ban</span>'+
            '<span class="v">'+svg(k.i)+'<span>'+d.temp+'°C</span>'+(typeof d.rh==='number'?('<span class="h">độ ẩm '+Math.round(d.rh)+'%</span>'):'')+'</span>'+
            '<span class="n">Ước tính theo mô hình Open-Meteo'+(at?(', cập nhật '+at+' giờ Việt Nam'):'')+'. Trung bình năm khoảng 19–21°C.</span>';
        }else{
          el.innerHTML=svg(k.i)+'<b>'+d.temp+'°C</b>';
        }
        el.classList.add('on');
      }
    }
    function hide(){ for(var i=0;i<slots.length;i++){ slots[i].style.display='none'; } }
    try{ var c=JSON.parse(localStorage.getItem(KEY)||'null'); if(c && c.d && (Date.now()-c.t)<TTL){ render(c.d); return; } }catch(e){}
    var url='https://api.open-meteo.com/v1/forecast?latitude='+LAT+'&longitude='+LON+
      '&current=temperature_2m,relative_humidity_2m,weather_code,is_day&timezone=Asia%2FHo_Chi_Minh';
    var ctl=window.AbortController? new AbortController() : null;
    var to=setTimeout(function(){ if(ctl) ctl.abort(); }, 6000);
    fetch(url, ctl? {signal:ctl.signal} : {}).then(function(r){ return r.ok? r.json() : Promise.reject(r.status); }).then(function(j){
      clearTimeout(to);
      var cur=j && j.current;
      if(!cur || typeof cur.temperature_2m!=='number'){ hide(); return; }
      var d={temp:Math.round(cur.temperature_2m), rh:cur.relative_humidity_2m, code:cur.weather_code, day:cur.is_day, time:cur.time};
      try{ localStorage.setItem(KEY, JSON.stringify({t:Date.now(), d:d})); localStorage.removeItem('pm-wx'); }catch(e){}
      render(d);
    })['catch'](function(){ clearTimeout(to); hide(); });
  }catch(e){}
})();


/* NÚT "BỎ QUA TỚI NỘI DUNG" (Chú duyệt 28/12/2026, học GreenSpacers) — cho người dùng bàn phím và trình đọc màn hình.
   Ẩn hẳn, chỉ hiện khi bấm Tab lần đầu; nhảy qua menu tới phần nội dung chính. Không đổi giao diện khi dùng chuột/chạm. */
(function(){
  try{
    if(document.querySelector('.pm-skip'))return;
    var t=document.querySelector('main, article, .art-body, .art-header, h1');
    if(!t)return;
    if(!t.id)t.id='noi-dung';
    if(!t.hasAttribute('tabindex'))t.setAttribute('tabindex','-1');
    var en=(document.documentElement.lang||'').toLowerCase().indexOf('en')===0;
    var st=document.createElement('style');
    st.textContent='.pm-skip{position:fixed;left:12px;top:-60px;z-index:10000;background:#1a1815;color:#f1ece2;font:500 14px/1.2 "Be Vietnam Pro",sans-serif;padding:12px 16px;border-radius:2px;text-decoration:none;transition:top .15s}'+
      '.pm-skip:focus{top:12px;outline:2px solid #bb8862;outline-offset:2px}#'+t.id+':focus{outline:none}';
    document.head.appendChild(st);
    var a=document.createElement('a');
    a.className='pm-skip';a.href='#'+t.id;a.textContent=en?'Skip to content':'Bỏ qua tới nội dung';
    document.body.insertBefore(a,document.body.firstChild);
  }catch(e){}
})();

/* MỤC LỤC "Trong bài này" (bản C, Chú chốt 29/12/2026) — thu gọn 3 mục + nút xem đủ; dải "mục đang đọc" + bảng trượt (điện thoại) và mục lục bên lề (≥1280px). Chỉ chạy khi bài có <nav class="pm-toc">
   (do tools/add-toc.py viết vào HTML). Máy tắt JS vẫn có mục lục gập trong bài. Chú duyệt thử 29/12/2026. */
(function(){
  try{
    var box=document.querySelector('.art-body .pm-toc'); if(!box) return;
    var body=box.closest('.art-body');
    var links=[].slice.call(box.querySelectorAll('ol a'));
    var items=links.map(function(a){var id=a.getAttribute('href').slice(1);return {id:id,h:document.getElementById(id),
      n:a.querySelector('.tn').textContent,t:a.querySelector('.tt').textContent,m:parseInt(a.querySelector('.tm').textContent,10)||1};}).filter(function(x){return x.h;});
    if(items.length<2) return;
    document.documentElement.classList.add('pm-has-toc');
    var more=box.querySelector('.pm-toc-more'), en=(document.documentElement.lang||'').indexOf('en')===0;
    if(more && items.length>4){
      var openTxt=more.textContent, closeTxt=en?'Show fewer':'Thu gọn';
      box.classList.add('peek'); more.hidden=false; more.setAttribute('aria-expanded','false');
      more.addEventListener('click',function(){ var p=box.classList.toggle('peek'); more.textContent=p?openTxt:closeTxt; more.setAttribute('aria-expanded',p?'false':'true'); });
    }
    var tot=items.reduce(function(s,x){return s+x.m;},0), ol=box.querySelector('ol').innerHTML, K=box.querySelector('.pm-toc-k').textContent, RD=(document.documentElement.lang||'').indexOf('en')===0?' min read':' phút đọc'; var UN=box.getAttribute('data-unit');
    var bar=document.createElement('button'); bar.type='button'; bar.className='pm-toc-bar'; bar.setAttribute('aria-haspopup','dialog');
    bar.innerHTML='<span class="bn"></span><span class="bt"></span><span class="bc"></span><span class="pg"></span>';
    var sheet=document.createElement('dialog'); sheet.className='pm-toc-sheet'; sheet.setAttribute('aria-label',K);
    sheet.innerHTML='<div class="grip"></div><div class="pm-toc-sh"><span class="k">'+K+'</span><span class="c">'+tot+(UN?' '+UN:RD)+'</span></div><ol>'+ol+'</ol>';
    var rail=document.createElement('nav'); rail.className='pm-toc-rail'; rail.setAttribute('aria-label',K);
    rail.innerHTML='<div class="rk"><span class="pm-toc-k">'+K+'</span><span class="rl"></span></div><ol>'+items.map(function(x){
      return '<li><span class="fill"></span><a href="#'+x.id+'"><span class="tn">'+x.n+'</span><span>'+x.t+'</span></a></li>';}).join('')+'</ol><a class="up" href="#top">'+(RD===' min read'?'↑ Back to top':(UN?'↑ Lên đầu trang':'↑ Lên đầu bài'))+'</a>';
    document.body.appendChild(bar); document.body.appendChild(sheet); document.body.appendChild(rail);
    bar.addEventListener('click',function(){ if(sheet.showModal){ sheet.showModal(); var on=sheet.querySelector('li.on'); if(on) on.scrollIntoView({block:'center'}); } else { box.classList.remove('peek'); box.scrollIntoView(); } });
    sheet.addEventListener('click',function(e){ if(e.target===sheet || e.target.closest('a')) sheet.close(); });
    rail.querySelector('.up').addEventListener('click',function(e){ e.preventDefault(); window.scrollTo({top:0,behavior:'smooth'}); history.replaceState(null,'',location.pathname); });
    var nav=document.querySelector('nav'), sLis=sheet.querySelectorAll('li'), rLis=rail.querySelectorAll('li');
    var bn=bar.querySelector('.bn'), bt=bar.querySelector('.bt'), bc=bar.querySelector('.bc'), pg=bar.querySelector('.pg'), rl=rail.querySelector('.rl');
    var ticking=false, last=-1;
    function upd(){
      ticking=false;
      var off=nav?Math.max(0,nav.getBoundingClientRect().bottom):0, b=body.getBoundingClientRect();
      bar.style.top=off+'px';
      rail.style.left=Math.max(16,b.left-244-36)+'px';
      var past=box.getBoundingClientRect().bottom<off && b.bottom>innerHeight*0.4;
      bar.classList.toggle('show',past); rail.classList.toggle('show',past);
      var k=0; for(var j=0;j<items.length;j++){ if(items[j].h.getBoundingClientRect().top<off+140) k=j; }
      var top=items[k].h.getBoundingClientRect().top, nx=items[k+1]?items[k+1].h.getBoundingClientRect().top:b.bottom;
      var frac=Math.min(1,Math.max(0,(off+140-top)/Math.max(1,nx-top)));
      var start=box.getBoundingClientRect().bottom+scrollY, end=b.bottom+scrollY-innerHeight;
      pg.style.width=(Math.min(1,Math.max(0,(scrollY-start)/Math.max(1,end-start)))*100)+'%';
      var left=0; for(var q=k;q<items.length;q++) left+=items[q].m; left=Math.max(1,left-Math.round(items[k].m*frac));
      rl.textContent=UN?('còn '+(items.length-k)+' tháng'):(RD===' min read'?left+' min left':'còn '+left+' phút');
      for(var r=0;r<rLis.length;r++){ var f=rLis[r].querySelector('.fill'); if(r===k) f.style.height=(frac*100)+'%'; else if(r>k) f.style.height='0'; }
      if(k===last) return; last=k;
      bn.textContent=items[k].n; bt.textContent=items[k].t; bc.textContent=(k+1)+'/'+items.length;
      bar.setAttribute('aria-label','Mục lục, đang đọc mục '+(k+1)+' trên '+items.length+': '+items[k].t);
      [sLis,rLis].forEach(function(L){ for(var i=0;i<L.length;i++){ L[i].classList.toggle('done',i<k); L[i].classList.toggle('on',i===k);
        var a=L[i].querySelector('a'); if(i===k) a.setAttribute('aria-current','location'); else a.removeAttribute('aria-current'); } });
    }
    function req(){ if(!ticking){ ticking=true; requestAnimationFrame(upd); } }
    addEventListener('scroll',req,{passive:true}); addEventListener('resize',req); upd();
  }catch(e){}
})();
