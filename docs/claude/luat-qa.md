# Luật grep & QA 1–26 (bản gốc §6, gồm 26b–26g)

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


## 6. LUẬT GREP & QA — 23 điều (khóa 8/2026, bổ sung 9/2026 — rút từ lỗi thật)

Điều 1–17 là 17 lần **audit tự động báo SAI** trong đợt rà 8/2026; điều 18–23 bổ sung 9/2026.
Mỗi luật = một lỗi đã thật sự
xảy ra. Đọc trước khi tin bất kỳ con số nào do script sinh ra.

1. **Không tin audit khi nó bảo XÓA.** Mở file, đọc markup thật, rồi mới xóa.
2. **Không tin audit khi nó báo "SẠCH".** Kiểm chéo tay ít nhất 1 ca trước khi kết luận.
   **2b — TRANG TRẮNG ĐO RA Y HỆT TRANG SẠCH** (khóa 13/9/2026, vấp thật). Server test
   `python3 -m http.server` chết giữa phiên, `page.goto()` fail, `.catch(()=>{})` nuốt lỗi —
   script QA in ra `tràn=false · reveal ẩn=0 · lỗi JS=0`, đọc y như một trang hoàn hảo. Thật ra
   DOM rỗng. **Luật:** mọi script QA Playwright phải đo thêm **một con số dương bắt buộc**
   (số ảnh, số `<h2>`, độ dài `document.title`) và **báo đỏ khi số đó bằng 0**; đừng chỉ đếm
   thứ-không-được-có. Trước khi chạy, `curl -o /dev/null -w "%{http_code}"` một trang để chắc
   server còn sống.
3. **Quét cả chữ số VÀ chữ viết** — `tháng 4` và `tháng Tư` là hai chuỗi khác nhau.
4. **Case-insensitive.** `Bốn phân khu` ≠ `bốn phân khu` (đã sót thật ở `llms-full.txt`).
5. **Kiểm ngữ cảnh, không chỉ chuỗi.** Chuỗi khớp chưa chắc là ca cần sửa.
6. **File dùng chung → phải QA CHỨC NĂNG THẬT**, không chỉ kiểm cú pháp. (`panorama-utils.js`
   gọi `openMenu()` chưa hề định nghĩa → menu mobile CHẾT trên 18 trang, `try/catch` nuốt lỗi,
   cú pháp vẫn hợp lệ. Chỉ Playwright bấm thật mới bắt được.)
7. **Quét cả HOA lẫn thường** — kể cả trong `<title>`, `og:`, JSON-LD.
8. **Meta/og/JSON-LD phải cùng độ chắc với thân bài.** Thân bài ghi "nghe nói 80% thất bại"
   thì meta KHÔNG được ghi phẳng "80% thất bại". Sai luật §2.6.
9. **Không đo nội dung đa ngữ bằng số ký tự.** CJK ≠ Latin — `.split()` báo trang ZH/JA
   "mỏng 104 từ" trong khi thật ra 2.4–3.1k ký tự, đủ ý. **So theo Ý, không theo đếm.**
10. **Đếm inbound phải tính cả href tương đối** — site dùng cả `href="/slug"` lẫn `href="slug"`.
    Chỉ đếm dạng `/slug` → báo nhầm 3 trang mồ côi (thật ra 0).
11. **Sửa dữ kiện phải quét cả `.txt` `.xml` `.json`, không chỉ `.html`.** Tầng dữ liệu mở
    (`llms.txt` · `llms-full.txt` · `feed.xml` · `data/*.json`) là thứ AI đọc TRƯỚC. Đã có lần
    HTML đúng mà 4 file này vẫn ghi số cũ suốt nhiều ngày.
12. **File tồn tại (HTTP 200) KHÔNG chứng minh nội dung đúng.** Phải mở đọc.
13. **Mọi kết luận "sạch" phải nêu rõ PHẠM VI đã quét** (bao nhiêu file, đuôi gì, có
    case-insensitive không). "Sạch" không phạm vi = vô nghĩa.
    **13b — ranh giới "thân bài" (khóa 30/8/2026, lỗi thật khi kiểm `/ram-vu-lan-nam-ban`):**
    khi kiểm "thân bài", nhớ khối FAQ hiển thị nằm **trong** `.art-body` — cắt tới
    `<div class="source-box">` là tính nhầm cả FAQ vào thân bài. Ranh giới đúng: từ
    `<div class="art-body">` tới `<h2>Câu hỏi thường gặp</h2>`.
    **13c — ranh giới CHUỖI CẤM khác ranh giới "thân bài" (khóa 1/9/2026, vấp LẦN HAI
    cùng chỗ):** khi quét chuỗi cấm (`Panorama`, tên chuyên mục cũ, CTA bán…), cắt tới
    `<div class="source-box">` là **bỏ sót khối Nguồn & lưu ý và khối "Đọc gì tiếp"** —
    hai khối người đọc vẫn đọc, AI vẫn trích. Đã lọt thật: ba bài Brief 04–06 còn
    "loạt Selection" và "Panorama không đại diện bên bán" trong khối Nguồn sau khi
    grep báo sạch. **Ranh giới đúng cho chuỗi cấm: từ `<div class="art-body">` tới
    `<div class="share-row">`.** Nhớ phân biệt hai ranh giới: đo *độ dày thân bài* thì
    dừng ở FAQ (13b); quét *chuỗi cấm* thì chạy tới nút Chia sẻ (13c).
    **13d — CHUẨN HOÁ `\xa0` TRƯỚC KHI SO (khóa 1/9/2026, lệch grep 3 lần trong một
    phiên):** site chủ động chèn `&nbsp;` để chống rớt chữ và chống vỡ tên vùng
    (`Nam&nbsp;Ban`, `25–30&nbsp;km`). Chính nó làm mọi grep chuỗi thật trượt: đếm
    "Nam Ban" thiếu, `str_replace` không khớp, số cũ tưởng đã sạch. **Mọi checker phải
    `html.unescape()` rồi `.replace('\xa0',' ')` trước khi so.** Khi thay chuỗi bằng
    `str_replace` thì ngược lại — phải lấy **nguyên văn raw có `&nbsp;`** từ file, đừng
    gõ lại bản có dấu cách thường.
14. **KHÔNG sửa vì checker báo thiếu. Chỉ sửa khi chứng minh được nó cải thiện chuỗi:**
    *được tìm thấy → được hiểu → được trích dẫn → được dẫn sang bài tiếp.* Đây là bộ lọc
    tối thượng, đứng trên mọi gợi ý của công cụ.
15. **Đổi câu hỏi FAQ → PHẢI đọc lại câu trả lời có còn khớp không** (khóa 29/8/2026, lỗi thật
    ở cụm Living Intelligence: đổi câu hỏi để chống trùng FAQ nhưng giữ nguyên câu trả lời cũ
    — câu trả lời viết cho câu hỏi cũ nên lệch hẳn với câu hỏi mới). Kiểm bằng **dạng câu**:
    câu hỏi **có/không** thì đáp phải mở bằng có/chưa/không, không phải "Nếu…"/"Nên…" (đó là
    đáp cho câu **nên hay không**, khác câu có/không); câu hỏi **khác gì / bao lâu / có đủ
    không / thế nào** thì đáp **không được** mở bằng "Nếu…", "Nên…", "Đừng…" (dấu hiệu đáp
    đang trả lời một câu hỏi có/không hoặc lời khuyên, không phải câu hỏi đã đổi). Trùng chữ,
    đếm H2/FAQ đúng số, không chuỗi cấm — vẫn có thể "sạch" mà câu hỏi/câu trả lời lệch nhau;
    grep không bắt được lỗi này, phải đọc từng cặp Q↔A bằng mắt.
    **15b — đừng tự tay tạo báo động giả (khóa 29/8/2026, rút từ tổng rà 13 ca):** câu hỏi
    có/không mà bản chất phụ thuộc điều kiện thì đáp mở bằng "Nếu…"/"Nên…" là ĐÚNG, không
    phải lỗi — đó chính là cách trả lời một câu hỏi vốn không có đáp án có/không cứng (11/13
    ca máy gắn cờ đợt 29/8 là báo động giả kiểu này). **Chỉ tính lỗi khi đáp né chốt rồi trôi
    sang một chủ đề khác hẳn** (kiểu ca đã vá: hỏi "một năm có đủ" mà đáp kể "ai hợp Nam Ban").
    Phân biệt: đáp có điều kiện nhưng vẫn xoay quanh đúng câu hỏi → giữ; đáp bỏ qua câu hỏi,
    quay sang trả lời một câu khác → sửa.
16. **Audio/asset sinh từ nội dung chỉ được chạy SAU khi nội dung đã lên `main`** (khóa
    30/8/2026, lỗi thật: chạy workflow audio cùng lúc với push nên nó checkout bản cũ, sinh
    ra MP3 đọc đúng chỗ vừa sửa — mà không ai thấy vì file vẫn tồn tại, vẫn phát được).
    Workflow chạy trên GitHub, nó `checkout` `main` tại thời điểm nó khởi động, KHÔNG thấy
    commit còn nằm ở máy. Trình tự bắt buộc: **commit → push → xác nhận `git ls-remote origin
    main` đã đổi → mới trigger workflow**. Kiểm sau khi chạy: `git log -1 -- audio/<slug>.mp3`
    phải trỏ commit MỚI HƠN commit sửa nội dung; nếu trỏ commit cũ hơn thì MP3 đang lệch, chạy
    lại với `overwrite=true`. Cùng luật này áp cho mọi asset sinh từ nội dung (ảnh OG tự cắt,
    sitemap tự sinh…), không riêng audio.
17. **Grep chuỗi LỒNG NHAU không được đếm thô** (khóa 30/8/2026, rút từ ca đặt tên
    `Chùa Linh Ẩn (Thiền viện Linh Ẩn)`). Khi một chuỗi cấm nằm **bên trong** một chuỗi hợp lệ,
    grep thẳng sẽ báo đỏ giả — nó bắt trúng chính cụm đang đúng. Phải **đếm cặp**: tổng
    occurrence chuỗi con phải bằng tổng occurrence cụm hợp lệ chứa nó; **bằng nhau là pass**,
    lệch một là có chỗ đứng độc lập. Cùng họ với Luật 4 (case-insensitive) và bài học "44 ca
    đỏ chỉ 1 ca thật": trước khi tin một con số grep, hỏi xem chuỗi cấm có thể là một phần
    của chuỗi đúng không.

18. **KHÔNG TRỘN ÂM LỊCH VỚI DƯƠNG LỊCH TRONG MỘT CÂU** (khóa 6/9/2026, 24 ca thật, 8 file).
    "Tháng Chạp" là tháng 12 **âm**, rơi vào khoảng tháng 1–2 dương. "Tháng Giêng" là tháng 1
    **âm**, khoảng tháng 2 dương. Ghép chúng cạnh tên tháng dương ("tháng Mười Một tháng Chạp",
    "từ tháng Mười tới tháng Giêng") là trộn hai hệ lịch trong một câu, và lệch hẳn bài trụ.
    Đã sửa cả 24 ca về dương lịch, khớp `/mua-ca-phe-nam-ban` (thu tháng 10 → tháng 1 năm sau,
    rộ tháng 11 và 12) và `/mua-bo-nam-ban` (Booth tháng 8 → tháng 12).
    **Luật:** mùa vụ, thời tiết, tiến độ, giờ giấc → **luôn dương lịch**. Chỉ dùng tên tháng âm
    khi câu đang thật sự nói chuyện âm lịch — Tết, rằm, cúng, giỗ. Quét định kỳ `tháng Chạp` và
    `tháng Giêng`; ca nào đứng cạnh tên tháng dương là lỗi.

19. **KHÔNG SUY CHỦ ĐỀ ẢNH TỪ TÊN FILE** (khóa 6/9/2026). Ảnh og đặt theo quy ước `<slug>.jpg`,
    nên **tên file trùng slug KHÔNG chứng minh ảnh chụp ở đó**. Ca thật: `ho-tu-liem-nam-ban.jpg`
    từng là toàn cảnh trung tâm kèm thác Voi và tượng Quan Âm, không phải hồ Từ Liêm — **đã vá
    6/9/2026**, giờ cắt từ ảnh thật của Chú (`ho-tu-liem-nha-mai-do-nam-ban.webp`, nhận diện bằng
    căn nhà mái đỏ sát mép nước); `thuy-dien-da-chomo-phi-to.jpg` là đường bê tông qua rẫy, không
    phải nhà máy — **chưa vá**. Ca thứ ba, **đã vá 13/9/2026**:
    `ho-me-linh-nam-ban-cam-ly-thuong.jpg` nguyên là một đồi chè — không hồ, không đập, không cầu;
    giờ cắt từ ảnh Chú chụp cầu Cam Ly Thượng, nhận diện bằng **biển xanh ghi Km13+335 ĐT.725**.
    Ảnh đồi chè cũ giữ lại dưới tên `doi-che-chua-ro-vi-tri.jpg`, chưa xác định vị trí nên chưa dùng.
    Bài học chung của cả ba ca: **bài không có ảnh thân bài thì og dễ bị gán tạm nhất** — cả ba ca
    đều rơi đúng vào nhóm đó. Đã đếm 13/9/2026: **39 bài `lang="vi"` không có `<figure>` mà vẫn có
    og đặt theo slug riêng** — tức 39 ảnh chưa ai mở ra nhìn lại. **CHƯA mở đợt rà**, đừng tự mở khi
    chưa được giao; rà thì mở từng ảnh ra xem, không suy từ tên.
    **Luật:** trước khi gắn, **mở ảnh ra nhìn**. Không xác định được chụp ở đâu thì **để trống**,
    không gắn tạm rồi chú thích chung chung. Caption chỉ được nhận đúng thứ nhìn thấy trong ảnh.

20. **ẢNH PUBLICATION KHÔNG ĐƯỢC MANG DẤU TIN RAO** (khóa 6/9/2026). Không dùng ảnh có **vạch
    khoanh ranh**, mũi tên, chữ chèn, khung highlight, hay bất kỳ chú thích đồ họa nào của tin
    rao. Ca thật đã loại: `nam-ban-thung-lung-ao-ho.webp` — rất hợp đoạn "nhiều mặt nước không
    có tên" nhưng có vạch đỏ khoanh một lô bán, đặt vào bài là lệch lane.

21. **AUDIO: CHỜ `audio-auto` ĐÁP XUỐNG RỒI MỚI DISPATCH** (khóa 6/9/2026, fail 2 lần liên tiếp
    cùng một nguyên nhân). `audio-auto.yml` tự chạy khi push nội dung; nếu dispatch
    `generate-audio-free.yml` ngay sau push thì hai workflow đua nhau, `audio-auto` commit
    trước, `git push` của run dispatch bị **reject** — MP3 sinh ra rồi vứt, run báo failure mà
    không phải lỗi sinh audio. **Trình tự đúng:** commit → push → **chờ commit của `audio-auto`
    đáp xuống `main`** → xác nhận `git ls-remote origin main` đã đứng yên → mới dispatch
    `generate-audio-free` với `overwrite=true`. Làm đúng thứ tự thì xong ngay lần đầu.
    Hệ quả của Luật 16, không thay thế nó.
    **Ảnh không đổi lời đọc** — bộ trích bỏ qua `<figure>`, nên chỉ thêm/đổi ảnh thì **không cần**
    sinh lại MP3; kiểm bằng chính `scripts/gen_audio_edge.py` thay vì đoán.
    **21b — SO LỜI ĐỌC VỚI BẢN TẠI COMMIT SINH RA MP3, KHÔNG PHẢI VỚI MỘT MỐC GIỮA DÒNG**
    (khóa 6/9/2026, vấp ngay trong phiên đặt Luật 21). Câu hỏi đúng luôn là: *lời đọc trong MP3
    đang có còn khớp lời đọc hiện tại không?* Nên mốc so sánh **bắt buộc** là
    `git log -1 --format=%H -- audio/<slug>.mp3`, rồi `git show <mp3-commit>:<slug>.html` và đưa
    cả hai bản qua `narration()`. Lấy bất kỳ mốc nào khác — kể cả "trước loạt sửa lần này" — sẽ
    bỏ sót mọi lần sửa nội dung nằm giữa commit MP3 và mốc đó. Ca thật: so với mốc giữa dòng ra
    "3 bài cần sinh lại", so đúng mốc MP3 ra **6 bài**; ba bài lọt là ba bài đã sửa chữ từ đợt
    trước mà MP3 chưa theo kịp. **Ngược lại, đừng tin `git merge-base --is-ancestor` giữa commit
    nội dung và commit MP3** — nó báo đỏ cả bài chỉ thêm `<figure>` (báo động giả kiểu Luật 17).
    Ancestry chỉ để khoanh vùng; quyết định phải bằng so `narration()`.
    **21c — ĐÃ VÁ GỐC 6/9/2026: hai workflow audio giờ tự rebase rồi thử lại 5 lần.**
    Nguyên nhân thật của cả ba lần fail không phải "dispatch sai lúc" mà là `git push` TRẦN
    trong `audio-auto.yml` và `generate-audio-free.yml` — `main` nhích một commit bất kỳ (kể cả
    commit không liên quan nội dung, như sửa chính CLAUDE.md) là run bị `! [rejected] (fetch
    first)`, MP3 sinh xong rồi vứt. Đã thay bằng vòng `git push || git pull --rebase origin main`
    lặp 5 lần ở cả hai file. Từ nay **không cần canh me `main` đứng yên nữa**; Luật 21 và 21b
    vẫn giữ để hiểu vì sao, nhưng cách chữa là ở workflow chứ không phải ở người bấm nút.
    **21d — VÁ TIẾP 7/9/2026: rebase KHÔNG đủ khi hai run cùng sinh một file MP3.**
    Bài MỚI thì `audio-auto` tự sinh MP3 (vì bài chưa có `<meta name="pm-audio">`), rồi
    push trước. Run `generate-audio-free` dispatch sau cũng sinh đúng file đó, rebase lên
    thì gặp **CONFLICT (add/add) trên file nhị phân** — git không tự gộp được, rebase dừng,
    MP3 vẫn bị vứt. Vòng rebase ở 21c chỉ xử được xung đột văn bản.
    Đã thay bằng: `git fetch` → `git rebase origin/main` → nếu đụng độ thì
    `git checkout --theirs -- audio/` (trong rebase, "theirs" là bản của commit đang được
    áp lại, tức bản vừa sinh) → `git add -A` → `git rebase --continue`.
    **Hệ quả cho người bấm nút: với BÀI MỚI thì đừng dispatch `generate-audio-free` nữa** —
    `audio-auto` đã sinh sẵn rồi, dispatch thêm chỉ tạo ra đúng cái đụng độ này. Chỉ dispatch
    cho bài CŨ vừa sửa chữ.
    **21e — RUN "SUCCESS" VẪN CÓ THỂ RA MP3 THIẾU ĐOẠN (vá 4/11/2026, ca thật).** Lượt sinh lại 33 bài chạy 3 giờ,
    báo success, nhưng 7 MP3 hụt 1/3 tới gần hết lời đọc: khúc 4.000 chữ quá 90 giây, hỏng cả ba lần thì script cũ
    bỏ qua khúc đó và vẫn ghi file. Đã sửa `scripts/gen_audio_edge.py`: khúc 1.500 chữ, chờ 150 giây, thử 5 lần
    (nghỉ 3–24 giây), hỏng một khúc là không ghi file, giữ MP3 cũ. **Kiểm sau mỗi lượt sinh nhiều bài:** so dung
    lượng MP3 chia số chữ lời đọc (`narration()`) với trung vị các bài; bài nào dưới ~0,85 là hụt. Lượt nhiều bài mà
    runner GitHub bị chặn tốc độ thì sinh ngay trong phiên Claude được: chạy chính script qua proxy của phiên (bọc
    `certifi` trỏ CA bundle của proxy + `proxy=HTTPS_PROXY`, không tắt kiểm TLS), lớp bọc để ở scratchpad.

22. **TỰA HỨA GÌ THÌ THÂN BÀI PHẢI CÓ** (khóa 6/9/2026, ca thật `/duong-ha-bac-nam-ban`). Đổi tựa
    thành "Nam Ban – Mê Linh" trong khi **"Mê Linh" xuất hiện 0 lần** trong thân bài là tựa hứa
    suông — hại cả người đọc lẫn xếp hạng. **Luật:** tựa và H1 chỉ được chứa địa danh, cụm hoặc
    khái niệm mà thân bài có nói tới. Đổi tựa thì kiểm ngay: cụm mới vừa thêm xuất hiện mấy lần
    trong thân bài — **bằng 0 thì phải bổ sung nội dung**, không để tựa đứng một mình. Bổ sung
    bằng **dữ kiện chứng minh được** (ca này: Buôn Chuối thuộc Mê Linh theo `/nen-xem-khu-nao-o-nam-ban`,
    Chi Lăng thuộc trung tâm theo `/dat-gia-lam-nam-ban` — dữ liệu sẵn trong repo, không lấy nguồn ngoài).
    **Kèm:** `<title>`, H1 và `og:title` phải là **một chuỗi thống nhất**, không để ba kiểu như bài
    đó từng có. Và khi bài khó tìm, nhớ lý do lớn nhất thường không phải kỹ thuật: **tên riêng mới
    chưa ai biết thì tự nó không kéo được ai** — phải gắn vào cụm người ta đã gõ.

23. **DỮ KIỆN CỦA XÃ BÊN CẠNH KHÔNG ĐƯỢC GÁN CHO NAM BAN** (khóa 6/9/2026, ca thật đã sửa).
    `/rau-hoa-cay-do-la-nam-ban` và `/dat-nam-ban-trong-cay-gi` ghi "một hợp tác xã rau hoa lập năm
    2015" như của Nam Ban. Tra ra đó là **Hợp tác xã rau, hoa công nghệ cao Nam&nbsp;Hà** — lập 2015
    tại **xã Nam Hà**, huyện Lâm Hà, do ông Phương và 10 nông dân; câu "có hộ trước kia trồng cà phê
    chuyển sang làm hoa nhà kính" cũng chính là chuyện của hộ đó. Đã gỡ khỏi cả hai bài, `llms.txt`
    và `llms-full.txt`. **Luật:** bài báo về "Lâm Hà" có thể trộn nhiều xã trong một bài — trước khi
    lấy một mô hình, hợp tác xã, con số hay câu chuyện hộ dân, **phải xác định nó thuộc xã nào**.
    Cùng họ với §5 (Nam Hà là xã riêng, cạnh Nam Ban chứ không thuộc). Nghi ngờ thì mô tả bằng
    **quan sát tại chỗ** thay vì dẫn mô hình của ai.


24. **NGHE "CÓ NHIỀU X, X LÀ Y" THÌ HỎI LẠI: "NHIỀU" LÀ SỐ LƯỢNG HAY LÀ MỞ ĐẦU CÂU?**
    (khóa 9/9/2026, ca thật). Chú nói *"Nam Ban có nhiều rừng thông, đồi thông tự trồng"* —
    đọc thành **rừng thông NHIỀU**, trong khi ý là **"nhiều cái trong số đó là thông tự
    trồng"**, còn tổng thể thì **ÍT**. Một chữ đọc lệch làm cả cụm hai bài đặt sai chỗ:
    viết bài trụ cho một tình huống hiếm, mở bài bằng "ai đi xem đất vài lần cũng gặp",
    và ngầm hứa tầm nhìn ổn định.
    **Luật:** dữ kiện về **mật độ / số lượng** thì hỏi lại trước khi viết, đừng suy từ
    ngữ cảnh. Câu mở bài kiểu *"ai cũng gặp"*, *"bao giờ cũng"*, *"đi vài lần sẽ thấy"*
    là **câu khẳng định mật độ** — chỉ viết khi có ground truth, không viết cho đủ giọng.

25. **`llms-full.txt`: MỖI ENTRY PHẢI CÓ `\n\n---\n\n## ` ĐỨNG TRƯỚC** (khóa 9/9/2026,
    hệ quả của chính đợt vá 22 ca hôm 8/9). Đợt đó chèn dòng `## tiêu đề` nhưng **thiếu
    dấu `---` phân cách**, nên 11 bài dính vào khối của bài trước — checker "thiếu `##`"
    vẫn báo 0 vì `##` có thật. Hậu quả thật: lần sinh lại entry sau đó **nuốt mất 5 bài**
    (163 → 158 URL), bắt được nhờ đối chiếu số URL trước/sau.
    **Luật:** sau mọi thao tác trên `llms-full.txt`, kiểm ba số — **tổng URL không đổi** ·
    **`split('\n---\n')` không có khối nào chứa >1 URL** · **không có khối rỗng**. Và khi
    cắt entry theo `rindex('\n---\n', k, nx)`, nhớ `nx` là vị trí của `\n` trước `## `
    nên slice **không chứa** ký tự đó — phải nới biên trên, nếu không `rindex` ném
    `ValueError` giữa chừng.


26. **H1 PHẢI LÀ CÂU NGƯỜI ĐỌC CÓ KHẢ NĂNG GÕ, KHÔNG PHẢI CÂU VĂN HAY DO NGƯỜI VIẾT ĐẶT**
    (Chú chốt 12/9/2026, ca thật `/vi-sao-nam-ban-nhieu-giao-dich`). H1 bản đầu là
    *"Đất vùng ven Đà Lạt nhiều nơi, sao Nam Ban xôm tụ hơn"* — đọc hay, nhịp đẹp, và
    **không ai gõ câu đó vào ô tìm kiếm**. Chữ "xôm tụ" là chữ của người viết, không phải
    chữ của người tra. Đã đổi thành *"Vì sao đất Nam Ban nhiều người mua bán hơn các vùng
    ven Đà Lạt khác?"*.
    **Luật:** trước khi chốt H1, hỏi một câu — *có ai gõ đúng cụm này không?* Câu đảo ngữ,
    câu hai vế kiểu "A nhiều nơi, sao B…", chữ địa phương hoặc chữ văn vẻ chỉ người viết
    dùng → đều là dấu hiệu H1 đang phục vụ tai người viết chứ không phục vụ tay người tra.
    Câu hay để dành cho câu dẫn (standfirst) và thân bài; H1 thì bám cụm người ta thật sự
    search. Kèm: `<title>`, H1, `og:title` và `headline` vẫn phải thống nhất (Luật 22).
    **Có thể còn bài khác vi phạm — CHƯA mở đợt rà.** Đợt sau đối chiếu H1 toàn site theo
    luật này; đừng tự mở khi chưa được giao.
    **26b — VẾ SAU CỦA TỰA HAI CÂU CŨNG PHẢI LÀ CÂU ĐỦ, NÓI NHƯ NGƯỜI THẬT** (Chú chốt
    24/9/2026, ca thật `/nam-ha-sap-nhap-nam-ban`). *"Nam Hà sáp nhập Nam Ban chưa? Nếu có
    thì đổi gì?"* — vế sau cụt, là chữ người viết rút gọn. Đã đổi thành *"…? Nếu sáp nhập thì
    có những thay đổi gì?"* — đúng câu người ta nói chuyện và gõ tìm. **Luật:** không rút chủ
    ngữ/động từ ra khỏi câu hỏi cho gọn ("Nếu có thì…", "Đổi gì?"); nhắc lại đủ việc đang hỏi.
    Tựa dài hơn một chút vẫn hơn tựa cụt. Nhớ kèm Luật 22: cụm mới trong tựa ("thay đổi") phải
    có trong thân bài.
    **KHÓA:** Không đổi title/H1 bài /nam-ha-sap-nhap-nam-ban tới hết 25/10/2026. (Chờ Google
    đọc lại tựa mới; đổi tiếp giữa chừng thì không biết tựa nào đem lại kết quả.)
    **26c — BẰNG CHỨNG TỪ 5 TRANG KẾT QUẢ CHÚ DÁN (24–26/9/2026), tổng hợp ở
    `docs/len-top-search-tong-hop.md`.** Cả bốn bài hụt top đều có tựa do người viết đặt, lệch
    chữ với câu gõ ("có đặc sản gì" ↔ "là gì", "hết bao nhiêu tiền" ↔ "giá bao nhiêu", "là gì,
    ở đâu" ↔ "ở đâu"). Quy trình khi Chú dán một trang kết quả: (1) tìm trang nhà của key;
    (2) tựa + H1 **mở đầu nguyên văn câu gõ**; (3) FAQ đầu = câu đó, câu đầu của đáp là đáp án,
    có số + ngày; (4) mỗi câu ở ô "Mọi người cũng hỏi" chưa có nhà thì thêm FAQ; (5) sửa chỗ AI
    Overview đang nói sai, có nguồn; (6) link từ /hoi-nhanh với chữ đúng câu tra; (7) báo Chú yêu
    cầu lập chỉ mục, rồi để yên 3–4 tuần. Key giao dịch ("bán đất … giá rẻ") thì Panorama
    vẫn đánh, nhưng bằng góc thông tin (số Index, bẫy), không làm trang rao — xem 26d. Đã áp 26/9: `/dac-san-nam-ban`,
    `/len-tho-cu-het-bao-nhieu-tien`, `/nam-ban-la-gi`,
    `/mua-dat-nam-ban-500-trieu-1-ty` (tựa chốt lại cùng ngày: "500 triệu đến 1 tỷ mua được đất gì ở Nam Ban?" —
    key "đất Nam Ban giá rẻ" có nhà riêng là `/dat-nam-ban-gia-re`, để hai trang Panorama không giành nhau),
    `/dat-nam-ban-gia-re` (bài mới 26/9, key "đất nam ban giá rẻ" và các biến thể),
    `/chuyen-len-nam-ban-song` (key "lên nam ban làm gì để sống", H1 đổi 26/9, mục "sống bằng gì" đưa lên đầu) —
    **khóa tựa sáu bài này tới hết 25/10/2026**, cùng lý do như bài Nam Hà.
    **27/9/2026 — key "nam ban chữa lành"** (Chú dán trang kết quả): site chưa có trang nào → dựng `/nam-ban-chua-lanh` — **tựa Chú chốt 27/9: "Đi chữa lành ở Nam Ban: nên đi đâu, ở đâu, mùa nào?"** (mở đầu bằng cụm Chú đưa; slug giữ nguyên)
    (tựa mở đầu nguyên văn câu gõ; góc riêng: không có "khu chữa lành", nhịp chậm, khi nào KHÔNG hợp, chữ "chữa lành" trong
    tin rao đất). Sửa hai chỗ AI Overview đang chép sai từ bài báo 2024: "thị trấn thuộc huyện Lâm Hà" (từ 1/7/2025 là xã
    Nam Ban Lâm Hà) và "khoảng 20 km²" (là thị trấn cũ 2.089 ha; xã nay khoảng 117 km²). KHÔNG nêu tên "Đồi Chữa Lành – Mê Linh
    Panorama" hay homestay nào (§5 kill-list luật 2). Câu "giá phòng một đêm" nhà ở `/homestay-nam-ban-co-lai-khong`, bài mới
    chỉ dẫn link. Đã thêm câu "Đi Nam Ban chữa lành thì đi đâu?" vào `/hoi-nhanh`. **Khóa tựa tới hết 27/10/2026.**
    **3/10/2026 — cụm key "ven Đà Lạt" (Chú dán 7 trang kết quả).** Nhà của từng key, đừng mở trang thứ hai:
    **CẬP NHẬT 27/12/2026 (Chú: "mình làm 2 keys, ven đà lạt và gần đà lạt"):** `/dat-gan-da-lat` là nhà của CẢ HAI key "đất ven Đà Lạt" và "đất gần Đà Lạt";
    tựa mới "Đất ven Đà Lạt, đất gần Đà Lạt: ở đâu, giá bao nhiêu?" (khoá). "Nhà ven Đà Lạt", "nhà gần Đà Lạt" → mục riêng trong `/mua-nha-xay-san-nam-ban`,
    KHÔNG có giá nhà vì Panorama chưa đo. Đối thủ datvendalat.vn thắng nhờ tên miền trùng key + tin rao; phần tin rao là việc của Villas, trụ cả vùng là GreenSpacers.
    Mốc đo: xem vị trí hai key ở báo cáo GSC khoảng 25/1/2027, trước đó không đổi tựa. Địa giới theo NQ 1671: D'Ran, Đơn Dương, Ka Đô, Quảng Lập là BỐN xã riêng.
    "đất nam ban giá rẻ" → `/dat-nam-ban-gia-re` (đã có, tựa đang khóa) · "đất ven đà lạt giá rẻ" → `/dat-gan-da-lat`
    (tựa đổi 3/10: "Đất ven Đà Lạt giá rẻ ở đâu? Vì sao nhiều người tìm đất gần Đà Lạt ở Nam Ban" — giữ cả key cũ "đất gần
    Đà Lạt") · "vùng ven đà lạt nào tốt nhất", "ven đà lạt nên chọn ở đâu", "đất ven đà lạt nên mua/chọn ở đâu", "vì sao nam
    ban ven đà lạt tốt nhất" → bài mới `/vung-ven-da-lat-nao-tot-nhat` (bảng tám vùng, dữ kiện CHỈ lấy từ các bài so sánh
    cặp trong repo; giá chỉ đưa số Nam Ban tự đo — Luật 23). `/len-lam-dong-nen-song-o-dau` giữ góc "cả tỉnh, theo mục đích
    lên ở"; `/vi-sao-nam-ban-nhieu-giao-dich` giữ góc "vì sao đông người mua bán". Dữ kiện đã sửa ở `/dat-gan-da-lat`: D'ran
    đi lối Trại Mát qua **đèo D'ran** (khoảng 35–40 km), KHÔNG phải đèo Ngoạn Mục; "Lạc Dương" từ 1/7/2025 tách hai (thị trấn
    cũ + xã Lát → phường Lang Biang – Đà Lạt; xã Lạc Dương mới là nơi khác). **Khóa tựa hai bài này tới hết 3/11/2026.**
    **12/10/2026 — key "mua đất nam ban cần kiểm tra gì" (Chú dán trang kết quả: Google lấy nhầm bài BÁN đất, /truoc-khi không có
    trong top 10 dù #1 cho "lưu ý gì").** Dựng nhà mới `/mua-dat-nam-ban-can-kiem-tra-gi` — tựa *"Mua đất Nam Ban cần kiểm tra gì? 10 việc
    nên làm trước khi đặt cọc"* (không dùng "ở đâu": key của `/tra-cuu-dat-nam-ban`; không dùng "lưu ý": key của `/truoc-khi-xuong-tien`).
    Góc riêng: danh sách mười việc theo thứ tự + **mốc 1/7/2025 không còn Phòng TN&MT huyện Lâm Hà** (sửa chỗ AI Overview còn bảo lên
    huyện): hồ sơ đất nộp gần nhất ở bộ phận Một cửa xã Nam Ban Lâm Hà (sang tên, tách thửa nộp được cả ở văn phòng/chi nhánh đăng ký
    đất đai); thông tin thửa đất do Văn phòng đăng ký đất đai tỉnh + chi nhánh khu vực giữ (28 chi nhánh, Báo Lâm Đồng 12/7/2025; mô hình
    cấp tỉnh + chi nhánh GIỮ NGUYÊN, không chuyển về xã — VBHN 90/VBHN-BNNMT, báo 8/1/2026; đừng viết "còn có thể thay đổi"); thông tin
    về người sử dụng đất chỉ cấp khi người đó đồng ý (NĐ 101/2024 Đ61 k3). Không viết hướng dẫn thủ tục từng bước, không nêu tên chi
    nhánh cụ thể. FAQPage chỉ giữ 3 câu (cần kiểm tra gì · "Phòng Tài nguyên và Môi trường huyện Lâm Hà còn không?" · kiểm tới đâu thì
    dừng) — câu "hồ sơ đất Nam Ban nộp ở đâu" có nhà là `/nam-ban-thuoc-xa-nao`, đừng đưa vào schema bài này; câu "đi xem đất cần hỏi gì" chỉ hiển thị (nhà gần: `/doc-the-dat-nam-ban`). Đã gỡ khỏi schema:
    "Mua đất Nam Ban cần kiểm tra những gì để an toàn?" ở `/mua-dat-nam-ban`, "Mua đất Nam Ban cần lưu ý điều gì?" ở `/kinh-nghiem-mua-dat-nam-ban`
    (nhà là `/truoc-khi-xuong-tien`). og bài này cắt từ `duong-vao-khu-dat-xa-nam-ban.webp` (biển số xe đã làm mờ) — tấm lô rào cọc
    `lo-dat-nam-ban-coc-ranh` đã làm og cho 6 bài dưới tên khác, manifest không bắt được vì og đặt tên theo slug: muốn kiểm trùng thì
    so điểm ảnh (thu 240×126, chênh trung bình < ~10 là cùng tấm). Bài bán `/chuan-bi-truoc-khi-ban-dat-nam-ban` có một dòng `div.buyer-note` dẫn người mua sang (div nên
    không vào lời đọc). **Khóa tựa tới hết 12/11/2026.** Đo lại 3–4 tuần: nếu `/truoc-khi` rớt khỏi #1 cho "lưu ý gì" mà trang mới thế
    chỗ thì xem lại.
    **26g — LINK GIỮA 3 WEB: MỞ CÓ KIỂM SOÁT (Chú gật 2/10/2026, ô Villas và ô Panorama cùng thống nhất).**
    (1) **Chỉ trong câu chữ**, đúng chỗ người đọc cần đi tiếp. KHÔNG ở chân trang, thanh menu, khối lặp, trang lô.
    (2) **Trần:** Villas → Panorama 10–15 link; **Panorama → Villas tối đa 5 link**; Panorama → GreenSpacers chỉ ở bài nói về
    trông coi, làm vườn, lấn ranh (trỏ `greenspacers.vn/quan-ly-dat-nam-ban` hoặc `/xu-ly-lan-chiem-dat-tu-xa`, không trỏ trang chủ).
    (3) **ĐỔI 4/10/2026 (Chú chốt: "mấy câu giải thích như này đọc chán quá"): câu link KHÔNG giải thích hệ thống** — không "tôi có…",
    không "web bán đất cùng chủ với Panorama", không "Panorama chỉ chia sẻ chuyện vùng đất". Viết như bước tiếp theo của người đọc:
    *"Đã hiểu khu vực rồi thì có thể xem [những lô đất đang bán ở Gia Lâm] tại Nam Ban Villas."* · *"Ở xa mà cần người tại chỗ…?
    Có thể xem [dịch vụ quản lý đất Nam Ban] tại GreenSpacers."* Chữ trên link tả trang đích, tên web đứng ngoài link. Chuyện cùng
    chủ đã minh bạch ở schema (`#founder` worksFor + sameAs) và `llms.txt` mục "Cùng người phụ trách" — không nhắc lại trong câu. (4) **Không link giữa hai trang trùng ý định**, cả hai chiều: đất giá rẻ, phân lô, Nam Hà sáp
    nhập, bảng giá đất 2026, đấu giá, sân bay, khí hậu, Nam Ban có gì, có đáng sống, đất Đông Thanh, đất Mê Linh, tách thửa,
    lên thổ cư, `/mua-dat-nam-ban-500-trieu-1-ty` ↔ `/dat-nam-ban-duoi-1-ty/`, `/namban-index` ↔ `/thi-truong/gia-dat-nam-ban-hom-nay/`.
    (5) Link sang web khác mở tab mới (`target="_blank" rel="noopener"`). (6) **Số giá: hai số, hai định nghĩa** — Namban Index =
    giá rao thị trường (trung vị 4 loại đất); Villas = "giá các lô Nam Ban Villas đang bán". Panorama KHÔNG lấy số của Villas làm
    giá thị trường; Villas muốn nói giá thị trường thì trích Index kèm nguồn + ngày. (7) Người viết chung: anh Đoàn Quốc Duyệt,
    `@id` `https://nambanpanorama.com/#founder`. (8) Panorama không link tới trang "Nam Ban Sala" của Villas.
    **Link Panorama → Villas đang có (5/5, cập nhật 4/10/2026 theo rà soát của ô Villas):** `/dat-dong-thanh-nam-ban` → cụm lô
    ven hồ Đông Thanh (`/dat-nen/cum-dong-thanh-lakeview-retreat/`) · `/dat-me-linh-nam-ban` → `/dat-ven-da-lat/` · `/dat-gia-lam-nam-ban`
    → `/dat-gia-lam-nam-ban/` · `/dat-trung-tam-nam-ban` → `/dat-trung-tam-thi-tran-nam-ban/` · `/doc-tin-rao-dat-nam-ban` → trang tin rao
    mới. **ĐÍNH CHÍNH ĐIỂM 4 (Chú chốt 4/10/2026, "nói rất nhiều lần rồi"): CÙNG KEY NHƯNG NỘI DUNG HOÀN TOÀN KHÁC THÌ LINK ĐƯỢC** — bài
    khu Panorama (phân tích vùng) link sang trang khu Villas (lô, giá thật) cùng tên khu là đúng. Điểm 4 chỉ còn cấm link giữa hai trang
    **na ná nhau về nội dung** (cùng dàn ý, chép câu, chép số); đừng lấy "trùng key" làm lý do không link nữa. Cả 5 mở tab mới,
    câu viết theo (3). Schema: `#founder` có `worksFor` Nam Ban Villas + GreenSpacers và `sameAs`
    `https://nambanvillas.vn/gioi-thieu/#doan-quoc-duyet` (Villas trỏ ngược lại). `llms.txt` có mục "Cùng người phụ trách".
    **Đã đủ trần — muốn thêm thì phải bỏ một link cũ.** Link Panorama → GreenSpacers: `/giu-dat-nam-ban-tu-xa`,
    `/dat-nam-ban-chua-xay`, `/mua-nha-nam-ban-khong-o`.
    GreenSpacers đã có sameAs trỏ https://nambanpanorama.com/#founder và 2 link vào /dinh-gia-dat-nam-ban, /namban-index (tính vào phần link vào Panorama).
    **26e — ĐỢT BÀI BỔ SUNG 26/9/2026 (đối chiếu 72 trang Villas, 0 trùng nội dung đáng kể):** thêm
    `/bang-gia-dat-nam-ban` (Phụ lục 35, NQ 82/2025/NQ-HĐND), `/dau-gia-dat-nam-ban`, `/tuyen-tranh-nam-ban`,
    `/khi-hau-nam-ban`, `/du-lich-nong-nghiep-nam-ban`; đổi tựa `/nam-ban-co-dang-song` sang "Nam Ban có
    đáng sống không?…". Ba sự thật đã kiểm, đừng viết ngược: (1) **đấu giá đất ở Nam Ban tới 9/2026 chỉ
    thấy tài sản thi hành án và ngân hàng**, chưa thấy phiên nhà nước giao đất ở; (2) **chưa có dự án
    "tuyến tránh Nam Ban"** nào được công bố (có ĐT.725C tránh Tà Nung trong QĐ 1727/QĐ-TTg, đường tránh
    Đinh Văn trong QĐ 662/QĐ-UBND, và đề xuất tuyến thác Voi – Liên Khương); (3) **"Nam Ban Sala" không có
    văn bản chính thức nào**, công ty đứng tên đăng ký ngành chính là đất nghĩa trang — Panorama không
    viết bài này. **Bảng giá đất KHÔNG còn bắt buộc cập nhật hằng năm**: NQ 254/2025/QH15 (hiệu lực
    1/1/2026) — bảng giá chỉ sửa khi cần, hệ số điều chỉnh giá đất ban hành mỗi năm; đã sửa ở
    `/chi-phi-dat-dai-nam-ban`, `/len-tho-cu-het-bao-nhieu-tien`, `llms-full.txt`.
    **26d — HAI WEB CÙNG ĐÁNH MỘT KEY LÀ BÌNH THƯỜNG (Chú chốt lần cuối 26/9/2026, thay mọi ghi chú
    "nhường key" trước đó).** Hai tên miền độc lập được Google chấm riêng, cùng nằm trang 1 là chiếm hai chỗ.
    "Tự giành chỗ" chỉ xảy ra giữa hai trang **trong cùng một web** — nên trong Panorama vẫn giữ mỗi key
    một nhà. Rủi ro thật chỉ hai: (1) hai bài na ná nhau — cùng dàn ý, câu chữ, chép số của nhau → mỗi bên
    viết góc riêng; (2) link qua lại dày đặc kiểu web vệ tinh → chặn bằng trần số link và luật chỉ đặt trong câu chữ (Luật 26g). **Góc riêng:** Villas = lô thật, giá thật, dịch vụ, nút gọi; Panorama = phân tích, số đo
    Index, hướng dẫn. KHÔNG ép bên nào đổi tựa vì bên kia đang đánh cùng key. Chi tiết đợt chi phí: Panorama giữ mọi key **hỏi thông
    tin chi phí** ("chi phí san lấp, làm hạ tầng", "lên thổ cư giá bao nhiêu", "tách thửa", "sang
    tên"). Villas là trang bán hàng + dịch vụ: 7 trang chi phí bên đó đã đổi tựa sang "Dịch vụ …" /
    "Mua lô đã có hạ tầng hay tự làm", giữ nguyên đường dẫn. **Luật 3 web: xem 26g** (thay câu cũ "Villas không link sang Panorama"). Đừng đổi tựa bài Panorama sang câu
    không ai gõ để "nhường" Villas (đề xuất "cách tự ước chi phí làm hạ tầng đất vườn" đã bị bác).
    Số máy múc Chú cấp: "xe múc, xe nhỏ và xe lớn" (gõ Telex: "nbhort" = nhỏ, "lo0wn" = lớn) —
    400–800 nghìn/giờ là máy múc cỡ nhỏ tới lớn, bao công + dầu; **xe lu, xe ben chưa có số riêng**.
    **26f — CỤM CÀ PHÊ / BƠ / DÂU TẰM ĐÃ DÀY, RÀ NHÀ TRƯỚC KHI VIẾT (Chú nhắc 26/9/2026: "bài bơ và cafe
    đã viết rất nhiều, kể cả dâu tằm").** Hơn 30 trang vi đụng tới vườn. Nhà của từng câu, đừng mở trang mới:
    loài cà phê → `/ca-phe-nam-ban` · mùa hoa, mùa hái, công hái theo ngày → `/mua-ca-phe-nam-ban` ·
    năng suất, chi phí CHĂM 55–85 triệu/ha/năm, lời bao nhiêu → `/mua-vuon-ca-phe-nam-ban` · mua đất có vườn
    cà phê → `/mua-dat-co-vuon-ca-phe` · chi phí TRỒNG MỚI, mật độ, giá cây giống → `/chi-phi-trong-ca-phe-nam-ban`
    (26/9) · bơ lời bao nhiêu, mật độ bơ, chi phí sào bơ 8–15 triệu/năm → `/vuon-bo-loi-bao-nhieu` · mua đất có
    vườn bơ, bơ mấy năm cho trái → `/mua-dat-co-vuon-bo` · mùa bơ, giá bơ tại vườn → `/mua-bo-nam-ban` · diện
    tích dâu tằm (686 ha) → `/dau-tam-nam-ban` · làng nghề, du lịch canh nông → `/du-lich-nong-nghiep-nam-ban` ·
    công nhật chung, thuê làm vườn → `/thue-nguoi-lam-vuon-nam-ban` · cho mượn/thuê/ăn chia đất →
    `/hop-tac-canh-tac-dat-nam-ban`. **Không làm trang "chi phí trồng bơ" riêng** — khi có giá giống bơ thì thêm
    mục vào `/vuon-bo-loi-bao-nhieu`. Trước khi viết bài vườn mới: quét FAQPage toàn site tìm câu gần giống
    (đã bắt được câu dâu tằm trùng giữa `/du-lich-nong-nghiep-nam-ban` và `/dau-tam-nam-ban`, gỡ khỏi schema bài mới).
    **Số đã chốt 27/9/2026 (Chú gửi bản rà nhiều nguồn):** (1) **công hái cà phê** — bỏ "1.000 đồng/ký"; dùng
    mặt bằng **Lâm Đồng vụ 2025–2026: 1.500–2.000 đồng/ký quả tươi** (vụ trước 1.000–1.200; Người Lao Động qua
    VietnamBiz 29/12/2025), luôn ghi "chưa có số riêng cho Nam Ban". Kéo theo `/mua-vuon-ca-phe-nam-ban`: tiền hái
    vườn 2,5 tấn nhân ~19–25 triệu, chi phí 55–85 triệu/ha, lời 160–190 triệu, dòng tiền **0,6–1,1 %** giá trị đất
    (bản cũ ghi "1–2 %" là tính sai). (2) **Cây bơ 034 ghép 45.000–55.000 đồng/cây** (giá niêm yết ba vườn ươm,
    kiểm 27/9/2026; ông Dậu – Bảo Lâm bán 50.000 đồng năm 2023, Dân trí 10/6/2024) — đã vào `/vuon-bo-loi-bao-nhieu`.
    (3) **Công đào hố + trồng bơ: KHÔNG ghi số** tới khi có 2–3 báo giá thật ở Nam Ban. Định mức QĐ 17/2026 của
    Lâm Đồng là định mức cây xanh đô thị (hố 40×40), đừng nhân nó thành "giá công trồng bơ Nam Ban".
    (4) **Giá thuê chỗ ở Nam Ban (Chú cấp 27/9/2026):** villa mới xây 8–15 triệu/tháng (tùy nhiều yếu tố), nhà cho
    thuê bình thường 4–8 triệu/tháng, khách sạn 250–800 nghìn/đêm, homestay đầu tư bài bản làm chuyên nghiệp
    800 nghìn–1,2 triệu/đêm. Đã vào `/en/long-term-rental-nam-ban`, `/ko/dalat-handal-salgi`,
    `/homestay-nam-ban-co-lai-khong` (thay mức cũ 400 nghìn–1 triệu/đêm). Quy đổi USD theo ~26.000 đồng/USD.
    **Cụm khách nước ngoài (27/9/2026):** EN = hub cho mọi khách nước ngoài, KO = nhánh 한달살기; chưa làm FR/ZH/JA
    (chưa thấy nhu cầu). Đã sửa câu SAI "mua đất qua vợ/chồng người Việt là đường phổ biến, chắc nhất" ở 5 ngôn ngữ —
    đúng luật: người nước ngoài không đứng tên sổ đỏ, mua trong hôn nhân sổ chỉ ghi tên người Việt, người nước ngoài
    chỉ sở hữu nhà trong dự án thương mại. Trang tiếng Hàn dùng `word-break:keep-all`. Chờ làm: bài EN chi phí sống,
    bài EN visa + tạm trú 1–3 tháng (rà pháp lý riêng).

---
