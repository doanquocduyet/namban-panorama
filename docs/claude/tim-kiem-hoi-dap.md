# Ô tìm kiếm + hỏi–đáp miễn phí

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


### Ô TÌM KIẾM — CHỈ TRANG CHỦ + THANH MENU (Chú chốt 9/9/2026)

Chạy hoàn toàn client-side, không backend, không dịch vụ ngoài. Ba mảnh:
`tools/gen-search-index.py` → `search-index.json` (163 trang, ~123KB, gzip ~35KB) ·
phần cuối `panorama-utils.js` dựng giao diện · `index.html` có slot `#pm-home-search`.

- **Ô mở sẵn CHỈ ở trang chủ** (slot đó). Mọi trang khác chỉ có **icon kính lúp trong nav
  + trong menu mobile** — bấm mới mở lớp phủ. Đừng thêm ô mở sẵn vào bài, sai chốt.
- `search-index.json` **tải lười** — chỉ `fetch` lần đầu người đọc mở ô, không nặng trang.
- **Hai nhánh, đừng gộp.** Gõ **một chữ** → `searchOne`, 5 bậc, khớp trọn một từ trong
  tiêu đề đứng đầu. Gõ **từ hai chữ trở lên** → `searchMany`, **mọi chữ phải có mặt,
  không cần dính liền**. Thiếu nhánh sau thì gõ "chi phí tách thửa" ra **0 kết quả** —
  đã vấp thật 9/9/2026, vì bản đầu chỉ dò nguyên cụm làm chuỗi con.
- Ba lỗi đã vá, đừng làm lại: gộp một chuỗi dò thì "ho bai cong" ra bài đường Hà Bắc
  trước; chỉ so tiền tố thì "ho" ra "**Hợp** tác" trước "**Hồ** Thanh Trì"; chỉ dò nguyên
  cụm thì truy vấn nhiều chữ trượt sạch. **Đừng gộp lại `ft`/`f` làm một.**
- **Index KHÔNG chứa thân bài** — chỉ tựa + description + keywords. Nên câu ghép một chữ
  ở thân bài với một chữ ở tựa sẽ không khớp. Đã cân nhắc nhét thêm H2+H3 (83KB thô toàn
  site) và **cố ý bỏ**: ca thúc đẩy ý đó là "chi phí tách thửa", mà `/tach-thua-dat-nam-ban`
  không hề có chữ "chi phí" ở bất cứ đâu — kể cả H2. Thêm index không cứu được nội dung
  chưa có. Đây là Luật 14: chưa chứng minh được cải thiện thì chưa thêm.
- Chỉ index trang `lang="vi"` — ô search nằm ở trang tiếng Việt, trộn trang ngoại ngữ vào
  là trả kết quả người đọc không mở được.
- Phím `/` mở, `Esc` đóng. Không kết quả → "Chưa có bài nào về chuyện này." (không CTA).

### HỎI–ĐÁP MIỄN PHÍ — THẺ "TRẢ LỜI NHANH" + Ô HỎI ĐẦU `/hoi-nhanh` (Chú gật 19/11/2026)

Không AI, không máy chủ, 0 đồng: `chat-bot.js` chạy nền (Web Worker) trong máy người đọc, so câu hỏi với
`chat-index.json` (FAQPage + mục H2 + 39 mục tin của `/nam-ban-co-gi-moi`) rồi trả **nguyên văn** câu trả lời có sẵn,
kèm link bài (FAQ dùng `#:~:text=` để trình duyệt cuộn tới câu). Hai cửa vào, **KHÔNG icon chat nổi** (Chú chốt: không
làm rối web): (1) ô tìm kiếm — gõ thành câu thì thẻ "Trả lời nhanh" đứng trên "Bài liên quan"; không đủ chắc thì không
hiện thẻ, chỉ còn danh sách bài; (2) `#pm-ask` đầu `/hoi-nhanh` (chiều cao giữ sẵn trong CSS trang, không xô trang).
Câu hỏi không gửi đi đâu; GA4 chỉ nhận sự kiện `hoi_dap` (có/chưa có, bấm thẻ), không có chữ khách gõ.
`/demo-hoi-dap` đã gỡ, 301 về `/hoi-nhanh`; `chat-index.json`, `search-index.json` gắn `X-Robots-Tag: noindex`.
- **Sinh kho:** `python3 tools/gen-chat-index.py` cùng lúc với `gen-search-index.py` sau khi sửa bài. Quên thì workflow
  `site-sync.yml` tự sinh lại và commit (đã chạy sẵn thì hai file khớp, không tốn lượt deploy). `index-weekly.yml`
  sinh lại mỗi tuần để FAQ giá của Index trong bot theo kịp số mới.
- **Chấm trước khi đẩy mỗi lần sửa `chat-bot.js` / `gen-chat-index.py`:** `node tools/chat-eval.js -v`. Mốc 19/11/2026:
  bộ chỉnh 93/100 đúng ngay câu đầu, 0 trả bừa; bộ giữ lại (chưa dùng để chỉnh) 35/44, 1 sai bài, 2/8 câu web không có
  bài bị trả bừa. Số tụt (nhất là "sai bài", "trả bừa") thì không đẩy.
- **Đã vấp, đừng làm lại:** gộp thống kê có dấu/không dấu thì "mùa mưa" ra "mùa bơ"; tách ý theo chữ "còn" cắt nhầm
  "giờ còn cho chuyển"; bỏ "dau/tam/chung/dang/bay" khỏi câu gõ không dấu là mất đầu tư, dâu tằm, sổ chung, đáng sống,
  sân bay; chạy bot ở luồng chính thì dựng kho khựng ~0,4 s (máy chủ) — trên điện thoại còn lâu hơn.
