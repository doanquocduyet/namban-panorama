# Deploy, môi trường, báo cáo GSC, Playwright

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


## 4. DEPLOY & MÔI TRƯỜNG

- Push `main` → Vercel tự build production `nambanpanorama.com`.
- **VERCEL ĐÔI KHI NHỠ WEBHOOK — không tự deploy commit (gặp thật 26/7/2026).** Dấu hiệu: sửa/thêm
  ảnh rồi mà web không đổi, ảnh mới báo 404 dù đã commit+push đúng (ảnh cũ vẫn sống). Cách chữa:
  **đẩy 1 commit rỗng ép build** — `git commit --allow-empty -m "ép deploy" && git push origin main`.
  Vercel nhận commit mới → build lại → mọi thay đổi tồn đọng lên hết. Đây KHÔNG phải lỗi repo,
  đừng đi sửa code. (Hôm đó Chú test nhiều lần thấy "chưa sửa" thực ra là đang xem bản cũ do nhỡ deploy.)
- **VERCEL CHỈ CHO 100 LƯỢT DEPLOY/NGÀY (kinh nghiệm Villas 25/9/2026 — Villas đã dùng hết).** Dấu hiệu:
  đã lên `main` mà web vẫn bản cũ, status commit ghi `Deployment rate limited — retry in 24 hours`.
  Panorama ngày 25/9 có 49 commit lên `main` (bot fb/social/audio/index cũng tính). Luật:
  (1) `vercel.json` tắt deploy cho mọi nhánh `claude/*` (đã có) — đồng bộ nhánh trợ lý không tốn lượt;
  (2) **gom nhiều sửa nhỏ vào một commit**, đừng đẩy lẻ từng chữ; (3) **chưa thấy `success` ở
  `https://api.github.com/repos/doanquocduyet/namban-panorama/commits/<sha>/status` thì chưa được báo
  "đã lên web"**; thấy `rate limited` thì báo Chú, không đẩy thêm commit rỗng (commit rỗng cũng tốn lượt).
- **Nếu push bị `403` / "Resource not accessible by integration"**: GitHub App của Claude
  **chưa có quyền Contents: Write** trên repo (không liên quan public/private). Đây là việc
  Chú phải tự cấp — dán link + hướng dẫn từng bước, rồi chờ Chú xác nhận mới push lại.

### Báo cáo từ khoá GSC Panorama + Villas — MÃ HOÁ, KHÔNG ĐỂ CHỮ TRƠN (4/10/2026)
- Repo này **công khai**. Chú cấp service account Panorama quyền đọc `sc-domain:nambanvillas.vn` và chọn giữ số riêng
  tư → `scripts/gsc_queries.py` ghi báo cáo Panorama, Villas và bảng so 2 web vào thư mục tạm, `tools/gsc-encrypt.sh`
  mã hoá (AES-256 + RSA-OAEP, khoá công khai `scripts/gsc-public.pem`) rồi mới commit `docs/gsc-private/latest.*` và
  `<ngày>.*`. Workflow `gsc-report.yml`, thứ Hai hằng tuần. **Không bao giờ commit báo cáo từ khoá dạng chữ trơn.**
- **Khoá mở:** Google Doc "namban-panorama — khoá mở báo cáo GSC (đừng xoá, đừng chia sẻ)" trong Drive
  nambanpanorama@gmail.com (id `1SRBcAKlaUR_8LEdzB_8iHz36P4n351pqIHvsIh3jJZs`). Mở: đọc Doc bằng Drive MCP → lưu vào
  scratchpad → `tools/gsc-decrypt.sh <file> latest <scratchpad>/gsc`. Khoá và bản giải mã chỉ ở scratchpad, không vào repo.
- Không tạo được repo riêng (GitHub App 403), không đọc được artifact — nên chọn cách này. Bản Panorama 1/10/2026 từng
  commit chữ trơn (`d2cc69c`), đã gỡ khỏi cây; lịch sử git vẫn còn, chỉ số của Panorama.

### Chạy Playwright QA (môi trường web session)
- Môi trường 11/2026: Playwright và Chromium cài sẵn — `require('playwright')` (chạy với `NODE_PATH=$(npm root -g)`)
  và `chromium.launch()` không tham số. Đường dẫn cũ `/opt/pw-browsers/chromium-1194/...` đã không còn (vấp 5/11/2026).
  Máy nào báo thiếu trình duyệt thì dùng `executablePath: '/opt/pw-browsers/chromium'`. KHÔNG chạy `playwright install`.

---
