# Nam Ban Index `/namban-index` — luật đầy đủ

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


### NAMBAN INDEX `/namban-index` — TRANG HUB GIÁ ĐẤT (xếp lại 25/9/2026 theo mẫu Zillow/Nationwide, Chú duyệt)

Trang đỉnh nhất về giá đất của site. Đã soi 8 trang chỉ số giá (Zillow, Redfin, Rightmove, Zoopla,
CoreLogic, Domain, Batdongsan, FRED/Trading Economics — ghi chép ở scratchpad phiên 25/9) và chốt
nếp: **một câu đáp → bốn ô → bảng → bối cảnh → phương pháp**. Thứ tự mục: 01 Giá kỳ này · 02 Diễn
biến · 03 Về dữ liệu · 04 Tín hiệu (nhãn "phân tích của Panorama") · 05 Nhận định · 06 Bên trong
Index (hub: 18 ô bài liên quan) · 07 Trích dẫn · FAQ "Hỏi đáp nhanh giá đất Nam
Ban mới nhất". Đã bỏ: TL;DR, cta-strip 5 nút clay, hai mục trống "Tin rao đang được quan sát" và
"Báo cáo tháng".

- **Bộ sinh `tools/gen-index-history.py` là nguồn duy nhất của mọi con số trên trang.** Nó ghi vào
  6 cặp marker `IDX-LEAD / IDX-NOW / IDX-HIST / IDX-DATA / IDX-CITE / IDX-FAQ`, viết lại
  toàn bộ `FAQPage` JSON-LD, và CSS giữa `/* IDX-GEN:START */…END */`. **Đừng sửa tay bên trong
  marker** — sửa script rồi chạy `python3 tools/gen-index-history.py`. Workflow `index-weekly.yml`
  chạy script này sau mỗi lần đo (Chủ nhật 19:00 UTC). **Từ 25/9/2026 workflow chạy song song** (Chú gật):
  job `crawl` là ma trận 8 nguồn, mỗi nguồn một máy (mỗi máy chỉ gọi một host nên nhịp nghỉ với từng trang
  giữ nguyên), job `weekly` gộp artifact `raw-*` rồi aggregate → gen-index-history → **gen-llms-index-entry
  (tự đồng bộ `llms-full.txt`, không cần chạy tay nữa)** → commit. Một lượt từ ~60 phút còn ~25 phút.
  **NHÃN KỲ TỰ ĐỔI THEO THÁNG (Chú chốt 4/11/2026: "trang chủ vẫn ghi tháng 9, tìm cách auto, tôi không nhắc nữa").**
  Mọi chỗ ngoài trang Index cần ghi kỳ hiện tại thì bọc chữ tháng trong `<span data-idx-period>T10/2026</span>`
  (`data-idx-period="long"` → "tháng 10/2026"); bộ sinh quét mọi `*.html` và ghi lại theo **kỳ chính** (tháng mới chưa đủ
  3/4 ô thì vẫn là tháng trước). Đang dùng: thẻ "Namban Index · T…" ở trang chủ. Bộ sinh cũng dựng lại **dòng Index trong
  `llms.txt`** (số, chiều giá, lý do tháng trong `REASON`, khoảng nửa đầu năm) và nhãn "Namban Index · T…" trong bản chép
  trang chủ ở `llms-full.txt` — đừng sửa tay hai chỗ đó. Workflow tuần commit thêm `llms.txt` + mọi `.html` đã đổi.
  Thêm nhãn kỳ ở trang mới thì dùng span này, đừng gõ cứng tháng.
  **SỐ GIÁ Ở CÁC BÀI "GIÁ HIỆN TẠI" CŨNG TỰ ĐỔI (Chú chốt 19/11/2026: "luôn luôn phải cập nhật mới nhất").** Danh sách `LIVE`
  trong `gen-index-history.py`: `/hoi-nhanh`, `/dat-gan-da-lat`, `/dat-nam-ban-gia-re`, `/mua-dat-nam-ban-500-trieu-1-ty`,
  `/vung-ven-da-lat-nao-tot-nhat`, `/dat-nam-ban-khi-nao-thi-truong-phuc-hoi` (thêm 21/12/2026). Mỗi lượt đo, bộ sinh lấy bộ số đã in lần trước (`tools/idx-live-state.json`) rồi thay bằng số kỳ
  chính mới ở mô tả trang, FAQ trong schema, thân bài, bảng, tiền cả lô ("chừng 535 triệu"), `llms.txt`, `llms-full.txt`; bài đổi số
  thì `dateModified`, ô "Cập nhật d/m/yyyy", `lastmod` sitemap theo hôm nay, báo IndexNow, và gọi `generate-audio-free` cho bài có
  nghe bài. Chỉ thay chuỗi đúng khuôn: số đứng liền "triệu/m²", "(N tin)", "đo tới d/m/yyyy", "chừng … triệu/tỷ", "tháng M/YYYY" gắn
  thẳng với "giá rao"/"Index"/"(đo tới". Câu kể chuyện của một tháng ("quan sát cung cầu tháng 10/2026") đứng yên. Viết câu mới trong
  năm bài này thì giữ đúng khuôn đó. KHÔNG đưa vào `LIVE` bài có số lịch sử theo tháng (báo cáo tháng/quý, `/dat-nen-nam-ban-ngang-5m`).
- **Một bộ phân loại 4 nhóm cho mọi khối** (Chú chốt 25/9): đất nền tách thửa 150–300 m² · lô
  khoảng 500 m² có thổ cư (ngang 10–18 m, tách từ thời luật chưa cho tách nhỏ) · đất trên 1.000 m²
  (nông nghiệp tách từ rẫy) · lô có view hồ, đồi, toàn cảnh. KHÔNG dùng lại tên cũ "nông nghiệp diện
  tích lớn / khu tách thửa nhỏ / đặc biệt view". KHÔNG có mốc 2.000 m².
- **MỖI THỨ CHỈ MỘT NHÀ (Chú chốt 25/9/2026: "rà trùng, rút gọn").** Header chỉ có H1 + một dòng kỳ,
  không câu số (số nằm ngay ở bốn ô). Mục 01 = **giá bao nhiêu** (trung vị + n + khoảng rao nửa đầu
  năm + ghi chú loại), KHÔNG có dòng so sánh. Mục 02 = **tăng hay giảm**: một câu kết luận (chỉ tính
  tăng/giảm khi lệch >8 %; "nhích" 3–8 % coi như chưa đổi chiều) + bốn dòng chiều giá có % và tháng
  so + bảng tháng. **Luật câu kết (sửa 3/11/2026, Chú duyệt):** loại "ít tin" (dưới 20 tin ở một trong hai
  tháng so) KHÔNG tự quyết câu kết chung — kỳ 10/2026 từng in "đang tăng" chỉ vì lô view +27 % trên nền tháng 9
  có 15 tin. Lệch rõ >8 % quyết trước; không có thì ≥2 loại cùng "nhích" một chiều → "nhích xuống/lên"; còn lại
  "gần như đứng yên". Loại ít tin vẫn hiện dòng riêng, FAQ ghi "(ít tin)". **Lý do tháng chỉ nằm ở mục 04** (dict `REASON` là ground truth Chú cấp — 9/2026:
  mưa bão, kinh tế, cung nhiều hơn cầu; 10/2026: cung nhiều cầu ít, nhiều người bán muốn giải quyết nhanh nên
  giảm giá sâu để bán nhanh). **Giá tháng = ghi chú trên Index, KHÔNG mở trang tháng (Chú chốt 3/11/2026):** mỗi
  tháng một khối "Tín hiệu thị trường đất Nam Ban tháng M/YYYY" đầu mục 04 (viết tay). **Báo cáo quý = bài riêng**
  (`/thi-truong-dat-nam-ban-quy-N-YYYY`), Index chỉ giữ khối `#bao-cao-quy` cuối mục 04: vài con số chính mỗi quý +
  link bài chi tiết. Quý 1/2026 không có số (Index chưa có tin tháng 1–3); quý 1–2 dẫn về bài 6 tháng đầu năm.
  Bài quý 4/2026 viết đầu tháng 1/2027. Mục 01 chỉ một câu nêu nhóm nào thấp hơn khoảng nửa đầu năm
  rồi dẫn `#tin-hieu`. Nguồn/cách tính chỉ ở mục 03. Mục 07 chỉ còn ô trích dẫn + một dòng "Mọi trích dẫn vui lòng ghi nguồn Namban Panorama." (Chú chốt 25/9: bỏ dòng link json/csv hiển thị; file dữ liệu vẫn khai trong Dataset schema). Thẻ "Đọc gì tiếp" cuối
  trang không lặp ô đã có trong hub mục 06. FAQ được phép nhắc số (AI trích FAQ độc lập), nhưng hai câu
  FAQ không dùng chung câu văn. Thêm khối mới thì quét lại cụm 6 chữ lặp trong thân trang.
- **SỬA 22/12/2026 (Chú: "cứ làm tháng 12 — web phải luôn cập nhật mới nhất"): tháng mới nhất làm kỳ chính ngay khi MỌI loại
  đất có từ 5 tin** — loại 5–9 tin in trung vị "mẫu nhỏ" của chính tháng đó (ô ghi "N tin rao, mẫu nhỏ", mục 02 "chưa so", không vào
  câu kết chung), KHÔNG mượn số tháng trước. Còn loại dưới 5 tin thì mới quay về luật cũ dưới đây. Chạy lượt đo ngay từ phiên Claude:
  đổi `data/index/run-request.txt` rồi push (workflow `index-weekly.yml` có trigger push theo file này).
- **(Luật cũ, nay chỉ còn là phương án lùi) "Kỳ này" chỉ đổi sang tháng mới khi tháng đó đủ 3/4 ô từ 10 tin (vá 5/10/2026).** Lượt đo 4/10 lấy tháng 10
  mới 4 ngày làm kỳ chính → mục 01 còn 1/4 ô, mục 02 kết luận "mềm đi −29 %" từ 20 tin. Giờ tháng đang đo chưa đủ thì
  giữ tháng trước làm kỳ chính; tháng mới vẫn hiện trong bảng là cột "đang đo". Bảng mobile dùng `minmax(0,1fr)` cho cả
  hàng tên tháng lẫn hàng số — bảng có 5 tháng thì hai hàng mới thẳng cột ở 360.
- **Mẫu hai kỳ khác hẳn (|Δ| > 40 %) → in "không so được — mẫu hai tháng khác nhau", KHÔNG in %.**
  Từng in "+154 % khác hẳn" cỡ 28px — số tự nói "đừng tin tôi" mà vẫn đứng hàng chính; đã bỏ.
- **Bảng diễn biến = cột cố định theo tháng, tên tháng ghi MỘT lần ở đầu cột (chốt 25/9/2026 sau hai
  vòng Chú báo khó đọc).** Hàng = bốn loại đất, cột = các tháng có ít nhất một loại đủ số, mới nhất
  trước; cột tháng hiện tại tô nền forest rất nhạt. **ĐỔI 26/9/2026 (Chú: "dưới 10 tin thì vẫn có số liệu
  cụ thể, ghi vậy nhìn không chuyên nghiệp"):** ô 5–9 tin **in trung vị thật** (`median_small_vnd_m2` do
  `aggregate.py` lưu riêng) kèm nhãn nhỏ "9 tin · mẫu nhỏ", chữ số màu muted; ô dưới 5 tin ghi "N tin, chưa đủ
  để tính". Kết luận tăng/giảm, % so tháng, bốn ô mục 01 VẪN chỉ dùng ô từ 10 tin — số mẫu nhỏ chỉ để tham
  khảo. KHÔNG dùng "—" (Chú: "nhìn cùi bắp"), KHÔNG điền số ước.
  **Khối "Tổng hợp N tin còn đang rao" ở mục 03 (Chú giao 25/9/2026):** số tin + khoảng giá phổ biến p10–p90
  theo 4 loại, số tin theo khu (không giá theo khu), tự sinh từ `baseline`. Cố ý KHÔNG in trung vị ở khối này
  để khỏi tranh với mục 01. Tên loại hai tầng (tên chính + chi tiết chữ nhỏ) để không rớt chữ ở 390. Tháng
  mà không loại nào đủ số (vd 8/2026) thì không có cột, ghi chú nêu tên tháng. Mobile: hàng tên tháng
  giữ trên đầu, mỗi loại đất một khối, ba ô số thẳng cột bên dưới. Hai bản đã thử và bỏ: ma trận có
  "—", và dạng mỗi dòng tự ghi tháng của nó (cột lệch tháng, đọc rối).
- **KHÔNG có bảng giá theo khu (Chú chốt 25/9/2026: "không thực tế").** Từng có bảng trung vị
  gộp mọi loại đất theo Đông Thanh / Mê Linh / Gia Lâm — bỏ vì gộp loại đất nên số không nói lên
  giá thật của khu, và 357/640 tin chỉ ghi "Nam Ban". Mục 06 giữ các ô dẫn sang bài từng khu, không
  có số. Đừng dựng lại bảng này, kể cả khi `baseline.by_khu` vẫn còn trong `monthly.json`.
- **Bố cục đã khóa thẳng hàng (25/9/2026, Chú báo PC và mobile lệch):** bốn ô mục 01 dùng
  `grid-template-rows:subgrid` nên tên loại, số to, dòng so sánh, khoảng nửa đầu năm, ghi chú luôn
  cùng hàng dù tên dài ngắn khác nhau; ô nào thiếu khoảng nửa đầu năm vẫn in một dòng giữ chỗ.
  Bảng diễn biến xếp **tháng mới nhất trước**, mỗi tháng một ô rộng bằng nhau, nên tháng hiện tại
  luôn ở cột đầu. Đổi bố cục thì đo lại bằng Playwright ở 390/768/1440/1920, không chỉ nhìn một khổ.
  Sau khi sửa trang Index, chạy `python3 tools/gen-llms-index-entry.py` để đồng bộ `llms-full.txt`.
- **HAI VAI, KHÔNG LẪN (Chú chốt 25/9/2026): Villas ĐỌC TIN + LỌC TIN ĐĂNG; Panorama LÀM BÁO CÁO INDEX.**
  Bộ đọc bên Villas kỹ hơn (mở lại nguồn gốc từng tin, gộp tin đăng lại, loại xã khác) → kết quả của nó là
  đầu vào chính cho bảng tháng. Panorama không đọc lại từng tin, chỉ gộp, tính trung vị, viết báo cáo. Bộ quét
  7 trang của Panorama giữ làm phần bổ sung (cho số "tin còn đang rao" mỗi tuần). Muốn đổi vai thì hỏi Chú.
  **Bộ quét Panorama: GIỮ CHẠY TỰ ĐỘNG, KHÔNG SỬA NỮA (Chú chọn 25/9/2026).** Chạy trên GitHub bằng Python nên
  không tốn token; mọi cải tiến đọc/lọc tin làm bên Villas. Tắt ngay thì tháng 9 chỉ còn 1/4 ô có số (tin Villas
  riêng: 2/10/6/1 tin) và mất số tin còn đang rao. Chỉ đụng vào `crawl.py` khi nó hỏng (luật dừng báo nguồn về 0).
  Trên trang ghi "tin còn đang rao", không ghi "tin đang treo" (chữ nghề, Chú hỏi "là sao").
- **KEY "GIÁ ĐẤT NAM BAN (HÔM NAY)" — NHÀ LÀ `/namban-index` (Chú giao 12/10/2026: "dùng tất cả mọi cách").** Tựa/H1/og/headline:
  *"Giá đất Nam Ban hôm nay: giá rao từng loại đất, đo mỗi tuần"* (bỏ chữ "bảng giá" — đó là key của `/bang-gia-dat-nam-ban`, giá nhà
  nước). **Khóa tựa tới hết 12/11/2026.** `gen-index-history.py` giờ sinh luôn meta/og/Article description có số + ngày đo, FAQ #1
  "Giá đất Nam Ban hôm nay bao nhiêu một mét vuông?" (đáp mở bằng "đo tới …"), FAQ "bao lâu cập nhật", FAQ "giá thị trấn Nam Ban
  trên tin rao là giá ở đâu" (sửa chỗ AI Overview còn gọi "thị trấn Nam Ban, huyện Lâm Hà"), và bump `lastmod` + `changefreq weekly`
  của `/namban-index` trong `sitemap.xml` (trước đó lastmod đứng yên dù trang đổi mỗi tuần). Workflow tuần commit thêm `sitemap.xml`
  và tự báo IndexNow (commit của bot không kích `indexnow.yml`). Câu "500 triệu mua được gì" đã rời FAQ Index (nhà: `/mua-dat-nam-ban-500-trieu-1-ty`);
  câu "giá bao nhiêu một mét" đã rời schema `/mua-dat-nam-ban` và `/mua-dat-nam-ban-500-trieu-1-ty` (vẫn hiện, dẫn về Index).
  Mục 03 có dòng phân biệt giá rao với bảng giá nhà nước + link `/bang-gia-dat-nam-ban`. Chữ trên link vào Index nên là
  "giá đất Nam Ban hôm nay", không dùng "bảng giá".
- **Số tháng 9 cũ (4,06/2,33/1,37/3,16, 656 tin ngày 4/10) đã thay ở mọi bài trích làm "giá hiện tại" (12/10/2026):** `/dat-nam-ban-gia-re`,
  `/mua-dat-nam-ban-500-trieu-1-ty`, `/dat-gan-da-lat`, `/vung-ven-da-lat-nao-tot-nhat`, `/dat-nen-nam-ban-ngang-5m` (khoảng giữa 3,5–3,7,
  bảng 5x20…5x40 tính lại), `/hoi-nhanh`, `llms.txt`, `llms-full.txt`, `feed.xml`. Hai báo cáo `/thi-truong-dat-nam-ban-2026` và
  `/thi-truong-dat-nam-ban-quy-3-2026` chỉ thêm ô **"Đính chính 12/10/2026"** đầu bài — thân bài (nhận định theo số cũ) chờ Chú quyết viết lại.
  Câu "131 tin ngày 2/10" trong mục tín hiệu của Index giữ nguyên (số đo có ngày, không tính lại được).
- **SỰ CỐ 12/10/2026 — TIN NƠI KHÁC LẪN VÀO NHÓM "ĐÔNG THANH" (đã vá, Chú xác nhận số sai).** Lượt W41 đổi kỳ chính
  sang tháng 10 với đất nền **9,15 tr/m²**. Nguyên nhân: trang danh sách "xã Đông Thanh" của guland/thuviennhadat cài
  tin nổi bật nơi khác (nhà phố TP.HCM, Hà Nội, Đà Nẵng, Bình Dương, Hóc Môn…); tin không có địa chỉ JSON-LD nên bộ
  quét gán khu theo trang danh sách. Tháng 9: 87/104 tin "Đông Thanh" là tin nơi khác; tháng 10: 72/75; tháng 8 sạch.
  Vá: `aggregate.py` `foreign()` — (1) đường dẫn có địa danh nơi khác (khớp TRỌN CỤM) mà không có dấu riêng của Nam Ban
  → bỏ; (2) guland/thuviennhadat mang nhãn "Đông Thanh" phải có dấu địa phương trong đường dẫn — và `crawl.py` (thành
  phố/tỉnh xa so trọn từ, chỉ loại khi tựa/địa chỉ không có địa danh Nam Ban; tên thôn trùng quận Hà Nội + chữ "Hà Nội"
  → ngoài xã). Đã tính lại tuần 41 và tháng 9–10 từ dòng thô 30 ngày bằng `index-rebuild.yml` (chạy khô trước, chỉ chạy
  lại lượt đo MỚI NHẤT): tháng 9 đất nền 4,06 → **3,67**, lô 500 m² 2,33 → 2,24, đất trên 1.000 m² 1,37 → 1,60, lô view
  3,16 → 2,32; tháng 10 sạch mới 12 tin nên kỳ chính vẫn là tháng 9. Chẩn đoán chỉ đọc: `index-diagnose.yml`
  (`diagnose.py tokens` liệt kê tin bị loại theo nguồn + token để soát loại oan).
  **Token cố ý KHÔNG dùng (đã loại oan tin Nam Ban khi thử):** tên thôn trùng Hà Nội (long-bien, dong-ha, ba-dinh,
  tu-liem, thanh-tri, gia-lam, me-linh…), `tp-da-lat`/`xuan-huong` (tin Nam Ban ghi "cách TP Đà Lạt 9 km", "23 km tới hồ
  Xuân Hương"), `cu-chi` ("thổ cư chỉ 1 tỷ"), `nha-trang` ("Đông Thanh nhà trắng"), `long-an` ("Thăng Long an ninh"),
  `hai-phong` ("hai phòng ngủ"), `da-nang` ("đã nâng"), `lam-dong` làm dấu riêng (cả tỉnh). Thêm token mới thì chạy
  `index-diagnose.yml` xem bước "Tin bị loại vì địa danh" trước khi tin số.
- **Nguồn thứ 8 — tin rao Villas tổng hợp (thêm 25/9/2026, Chú giao: "bên đó làm sâu và nhiều tin hơn",
  "Villas đã đối chiếu nguồn gốc, đáng tin").** `crawl.py villasdigest` đọc
  `nambanvillas.vn/thi-truong/tin-rao-dat-nam-ban-moi/` (video môi giới + sàn, mỗi tin có ngày, KHÔNG có link
  gốc), nhãn nguồn `video môi giới + sàn (tổng hợp)` — khác `nambanvillas.vn` (lô Villas tự bán).
  **KHÔNG ghi tên Villas là nguồn của nhóm này ở chỗ công khai (Chú chốt 25/9/2026: "không cần ghi nguồn là
  nambanvillas, bộ đọc tin bên đó xịn hơn, cứ lấy kết quả mà dùng")** — trang, Dataset schema, `monthly.json`
  chỉ tả đúng loại tin (video môi giới + sàn, có ngày đăng, đã đối chiếu nguồn gốc). Tên trang tổng hợp chỉ
  nằm trong `tools/` (không lên web, `.vercelignore`). Đừng thêm lại tên vào mục 03. `aggregate.py`
  dùng nhóm này **chỉ cho bảng tháng**: không vào mốc nền/tuần (không biết tin còn treo), không tính "tin
  mới", gộp trùng với tin tự đo KHÔNG xét khu (tin tự đo giữ trước vì có URL). Tin Nam Hà bị loại (xã
  khác). Có luật dừng riêng: nguồn này về 0 tin mà lần trước có → không sinh lại trang (bảng tháng sẽ tụt).
  **Tháng đã qua KHÔNG tụt mẫu (25/9/2026):** sàn gỡ tin sau 2–3 tháng (Chợ Tốt chỉ còn tin từ 27/8), nên
  `aggregate.py` chỉ ghi đè một tháng đã qua khi mẫu mới ≥ mẫu đã lưu — không thì tháng 6 sẽ tự rơi về "dưới
  10 tin". Tháng hiện tại vẫn tính lại mỗi lần. Bài học: tin phải được lưu lúc còn trên mạng, tìm lại sau là mất.
  Mục 03 tự in một câu nêu số tin và tháng bổ sung. Luật "ít hơn 15 tin mới" chỉ xét khi lần đo trước cách
  ≥6 ngày, để chạy lại trong tuần không bị chặn oan.
- **MỘT TRANG, KHÔNG TÁCH (nghiên cứu 26/11/2026, Chú hỏi "Index nên là 1 trang xuyên suốt hay tách"; 5 hướng + 2 phản biện):**
  mọi biến thể "giá đất Nam Ban / mới nhất / hôm nay / 2026 / bao nhiêu 1 m² / Lâm Hà Lâm Đồng / thị trấn Nam Ban / tăng hay giảm" về
  `/namban-index`. Đã tách đúng theo ý định, không theo kỳ: báo cáo quý là bài lưu trữ, giá nhà nước ở `/bang-gia-dat-nam-ban`, ngân sách / giá rẻ /
  ven Đà Lạt mỗi thứ một trang LIVE. KHÔNG mở trang tháng/biến thể, không tách theo loại đất/khu, không đổi slug, không gắn tháng vào tựa.
  Căn cứ: Google khuyên một URL lặp lại cho nội dung theo kỳ; chỉ mục đang nghẽn (142/219); mẫu mỗi loại mỗi tháng chỉ 10–49 tin.
  Sổ chờ (cần Chú duyệt, sau hạn khoá tựa): thử MỘT đổi tựa Index có "xã Nam Ban Lâm Hà, Lâm Đồng"; viết lại `/mua-dat-nam-ban-500-trieu-1-ty` theo tầm tiền.
  **Bộ sinh đã vá 26/11:** (1) dòng `llms.txt` dạng `- [tựa](url)` cũng được tự đổi số, số không đơn vị trong dòng llms LIVE cũng thay;
  (2) thay số MỘT LƯỢT bằng bảng tra (trước đây thay nối tiếp nên 2,4→2,3 rồi 2,3→2,1 dây chuyền) và cặp không đổi vẫn tính để bắt trùng;
  (3) "(mốc d/m/yyyy)" cũng đổi; (4) chỉ đổi `dateModified`/`lastmod` của Index khi khối số hay FAQ đổi thật.
  **Trang `/en/land-prices-nam-ban` sửa tay MỖI THÁNG** cùng lúc viết khối "Tín hiệu" (đoạn "November against October" là chữ kể, không tự đổi được);
  `tools/check-idx-stale.py` chạy trong lượt tuần, báo `::warning::` khi trang LIVE / trang EN / dòng llms còn ngày đo hay kỳ cũ.
- **batdongsanonline.vn DỪNG HOẠT ĐỘNG (~22/11/2026)** — trang chủ là thông báo dừng, mọi trang danh mục 404; lượt W48 (23/11)
  bị luật dừng chặn vì "nguồn về 0". Đã gỡ khỏi ma trận `index-weekly.yml` + `so-sanh-vung.yml`, thêm `RETIRED` trong `aggregate.py`
  (nguồn đóng cửa về 0 không tính là bị chặn), `n_src` 7 → 6, `meta.method` + Dataset ghi "batdongsanonline.vn tới 15/11/2026".
  Tin cũ của nguồn này vẫn nằm trong các tháng đã đo. Nguồn khác đóng cửa thì làm y vậy, đừng tắt luật dừng.
- **thuviennhadat.vn HỎNG TẠM (~20/12/2026):** mọi trang danh sách chuyển 302 về `/ban-nha-dat-toan-quoc`, trang đó tự chuyển về
  chính nó (vòng lặp); trang chủ vẫn chạy. Lượt đo 20/12 bị luật dừng chặn. 22/12 cho vào `RETIRED` (TẠM) nhưng GIỮ trong ma trận
  `index-weekly.yml` để khi họ sửa xong tự có tin lại — lúc đó gỡ khỏi `RETIRED`. Nguồn này ~21 tin/tuần trên ~670.
  **Khối tín hiệu tháng 12/2026** viết 22/12 theo Chú ("giao dịch tương đương tháng 11, giá ko còn giảm nữa") + `REASON[2026-12]`.
- **Nguồn ghi "7 trang"** (nay 6) = danh sách quét trong `meta.method`, không đếm theo tháng có tin (mogi
  tháng 9 = 0 tin nhưng vẫn là nguồn). Có `nambanvillas.vn` (web cùng chủ) trong danh sách — đã khử
  trùng với 6 nguồn còn lại; chưa ghi chú xung đột lợi ích trên trang, cân nhắc sau.
- **Index KHÔNG có nghe bài (Chú chốt 25/9/2026: "trang này index thì không cần có file đọc").**
  Trang có `<meta name="pm-audio" content="none">` → `panorama-utils.js` không chèn nút, và
  `scripts/gen_audio_edge.py` bỏ qua file (cả `audio-auto` lẫn `generate-audio-free`). MP3 cũ đã xóa.
  Đừng dispatch audio cho slug này; đừng đổi meta về đường dẫn mp3. Cơ chế `content="none"` dùng
  được cho mọi trang bảng số sau này.
  **Đã rà toàn site 25/9/2026 (164 trang vi có container):** chỉ thêm hai trang cùng loại — `/brief`
  (mục lục các số Brief, 63 từ đọc) và `/nam-ban-co-gi-moi` (danh sách cập nhật, 68 từ) — đều đổi
  sang `none`, MP3 xóa. Các hub `/dat` `/dau-tu` `/nam-ban` `/hoi-nhanh` `/trao-doi` `/doc-lo-dat`
  vốn không có container nên chưa bao giờ có audio. Bài ngắn nhưng là văn (`/dac-san-nam-ban` 279 từ,
  `/mot-ngay-o-nam-ban` 338 từ) GIỮ audio. Trang mới dạng danh sách/bảng/hub → đặt `none` ngay từ đầu.
  **MỞ RỘNG 27/9/2026 (Chú chốt: "bỏ hết audio ở các bài tiếng nước ngoài; các bài tiếng Việt như Index, báo cáo,
  nhiều số liệu và phức tạp cũng bỏ luôn"):** (1) **Mọi trang ngoại ngữ (en/fr/zh/ko/ja) KHÔNG có audio** — code đã
  chặn sẵn (`panorama-utils.js` bỏ qua khi `lang≠vi`, `gen_audio_edge.py` bỏ qua trang ngoại ngữ); đừng mở lại, đừng
  gắn MP3. Lý do: không giúp lên top/AI, giọng máy nước ngoài đọc sai tên tiếng Việt, tốn công bảo trì. (2) **24 bài
  tiếng Việt dày số liệu đổi sang `content="none"`, MP3 đã xóa** (thư mục audio 458 → 383 MB): bảng giá đất, khí hậu,
  chi phí trồng cà phê, chi phí san lấp, chi phí đất đai, lên thổ cư, xây nhà nhỏ bao nhiêu tiền, thuê người làm vườn,
  sào bơ lời bao nhiêu, mua vườn cà phê, đấu giá, đất giá rẻ, tuyến tránh, du lịch nông nghiệp, quy hoạch chung, bản đồ
  quy hoạch, quy hoạch 2050, chuyển mục đích, đất vườn xây được gì, tách thửa, đường Hà Bắc, Lâm Hà trước/sau sáp nhập,
  xã Nam Ban Lâm Hà, đọc tin rao. Cách chọn: lời đọc dày số (≥ ~50 con số/1.000 từ) hoặc có bảng giá/chi phí/số liệu/
  quy định. **GIỮ audio** cho bài văn có bảng so sánh bằng chữ ("Muốn gì / Nghiêng về", Nam Ban hay D'ran…), bài
  mùa vụ, bài chuyện. **Bài mới thuộc loại số liệu/chi phí/quy định/báo cáo → đặt `none` ngay khi dựng**, đừng để
  `audio-auto` sinh rồi mới gỡ.
  **Rà lại 5/11/2026 (Chú nhắc "không phải bài nào cũng có audio"):** 35 trang vi đặt `none`, 0 MP3 sót; 0 trang ngoại ngữ
  có audio; 153 trang vi có audio. Lượt sinh lại 33 bài ngày 4/11 chỉ đụng bài vốn đã có audio (script bỏ qua trang `none`).
  Bảy bài đăng sau 27/9 có audio do `audio-auto` tự sinh (`/nam-ban-chua-lanh`, `/trung-thu-nam-ban`, `/dat-phan-lo-nam-ban`,
  `/nam-ban-giong-vung-nao-tren-the-gioi`, `/vung-ven-da-lat-nao-tot-nhat`, `/mua-dat-nam-ban-can-kiem-tra-gi`,
  `/kinh-doanh-bat-dong-san-nam-ban`) — đã xét theo luật trên, có người phản biện: cả bảy là văn, sự kiện, so sánh bằng chữ,
  hướng dẫn (số và quy định chỉ một hai câu rồi dẫn sang bài `none`), nên **GIỮ audio cả bảy**. Đừng rà lại bảy bài này.
- **og:image của Index = ảnh Chú thiết kế** (`/images/namban-index.jpg`, 1200×630, có chữ trên hình —
  ngoại lệ Chú cấp 25/9/2026 cho riêng trang này, không áp cho bài thường). Ảnh cũ `namban-index-gia-dat.jpg` đã xóa.
- Giọng (CHỈ trang `/namban-index`, không phải luật toàn site — xem §2.1): thân bài "chúng tôi"; "tôi" chỉ trong khối trích có nút chép (`#khong-phai-da-lat-gia-re`)
  và **câu chốt founder ở cuối bài** (`figure.idx-coda`).
- **Câu chốt founder cuối bài — ĐÃ CHỐT 25/9/2026 sau 3 demo (Chú chọn bố cục B + kiểu chữ A, bỏ
  nhãn "Lời kết").** Sau FAQ, trước nút Chia sẻ. Dải rộng hết màn hình, nền forest 10 % pha lên
  `--paper` (xanh pha be, không thêm màu mới). Bên trong: cột 740px canh trái, một đường kẻ dọc 1px
  `--forest`; hai đoạn Fraunces 300 chữ đứng, màu ink; câu hỏi cuối tách dòng riêng, Fraunces 400 màu
  `--forest-deep` (không phóng to); vạch 36px clay-soft; tên Fraunces nghiêng; "Người sáng lập Namban
  Panorama" và "Tháng 9/2026" in hoa nhỏ giãn chữ, mỗi thứ một dòng. Đã thử và BỎ: dải xanh đậm + dấu
  ngoặc to + chữ phóng lớn (Chú: "quá lố"); một đoạn trơn không nền (Chú: "nhìn y chang ở trên").
  Giữ nguyên văn Chú, không nút, không thêm nhãn. Câu dẫn Chú viết ("Giá rao bán là thứ dễ nhìn thấy nhất…")
  nằm ở mục 03, không ở header.
- **Đường liên hệ & ký tên (25/9/2026, sau khi đóng vai 5 tệp khách):**
  (1) **Dòng ký tên đầu trang** dưới dòng kỳ: *"Đo và tổng hợp bởi Namban Panorama, tại Nam Ban · cách đo"*
  (dẫn `#du-lieu`). Đã tra: ký "team" / "đội ngũ" / "nhóm nội dung" bị người đọc và AI coi là vô danh,
  giảm tin; tin nhất là nói rõ **ai làm · làm cách nào · ở đâu** (đúng ba câu Google hỏi người chấm).
  KHÔNG dùng chữ "team", "đội ngũ". Tên Chú giữ ở câu chốt cuối bài.
  (2) **Khối liên hệ trầm nằm TRONG dải câu chốt founder**, ngay dưới ký tên — `panorama-utils.js` ưu
  tiên đặt vào `#pm-endcontact-slot` nếu trang có. Trang khác không có slot thì giữ chỗ cũ.
  (3) **Câu hỏi của khối liên hệ theo từng trang** — dict `QS` trong `panorama-utils.js`. Index:
  *"Muốn biết một lô cụ thể đang chốt quanh mức nào?"* (khớp câu người đọc tự nảy ra sau khi trang nhắc
  "giá rao chưa phải giá chốt"). Trang không có trong `QS` giữ câu mặc định. Vẫn không nút, không "ngay".
  (4) **Giải nghĩa "trung vị"** một dòng dưới H2 mục 01. Neo `#du-lieu #tin-hieu #hub` có
  `scroll-margin-top:96px` để không bị thanh menu che khi bấm.
- **Sổ chờ Index (mở khi đủ dữ liệu, Luật 14):** mục "Kỳ trước" mỗi tháng một trang khi bảng có ≥3
  tháng liền · sparkline SVG khi ≥4 kỳ · bảng so Nam Ban / Nam Hà / Tà Nung khi tự đo được cả ba với
  ngưỡng 10 tin (không lấy số trang khác điền vào, Luật 23). Cố ý KHÔNG làm dù trang xịn có: chỉ số
  điểm chuẩn hoá, dự báo 1 năm, thang nóng/nguội, màu xanh/đỏ tăng giảm, chart JS, PDF, paywall.
