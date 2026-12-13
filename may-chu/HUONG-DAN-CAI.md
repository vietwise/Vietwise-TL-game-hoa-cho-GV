# Cài máy tạo game cho app Trợ lý Game-học

Từ bản này, Thầy Cô tạo game **ngay trong app**: điền phiếu, chọn ảnh trang sách, bấm **Tạo game**. Không cần tải Skill trên Drive, không cần tài khoản Claude. Game lưu thẳng vào thẻ **Game của tôi**.

App gọi một máy chủ nhỏ của Vietwise (Cloudflare Worker, miễn phí). Máy này giữ khóa Claude Console của chị. Khóa không bao giờ nằm trong app, nên không ai lấy được.

```
App Thầy Cô ──phiếu + ảnh──▶ Máy tạo game (Cloudflare, giữ khóa) ──▶ Claude API (Console của chị)
     ▲                                   │
     └──────────── JSON game ◀───────────┘   app tự dựng trang chơi có logo Vietwise
```

Chưa cài máy này thì app vẫn chạy như cũ (dán phiếu vào Claude đã cài Skill). Cách cũ vẫn giữ làm dự phòng.

## Việc chị làm (một lần, khoảng 15 phút)

### 1. Claude Console: tạo khóa và đặt trần chi tiêu
1. Vào https://platform.claude.com, đăng nhập tài khoản Console của Vietwise.
2. **API Keys > Create Key**, đặt tên `tro-ly-game-hoc`. Chép khóa (bắt đầu bằng `sk-ant-`). Khóa chỉ hiện một lần. **Không gửi khóa này cho ai, kể cả Claude trong chat.**
3. **Settings > Limits** (Giới hạn chi tiêu): đặt trần mỗi tháng, ví dụ 100 USD. Đây là lớp chặn chắc chắn nhất: chạm trần thì Console tự ngừng.

### 2. Cloudflare: tạo máy tạo game
1. Vào https://dash.cloudflare.com, tạo tài khoản miễn phí (email của Vietwise).
2. **Storage & Databases > KV > Create**: đặt tên `so-dem-game-hoc`.
3. **Workers & Pages > Create > Worker** (mẫu Hello World), đặt tên `tao-game-hoc`, bấm **Deploy**.
4. Bấm **Edit code**, xoá hết mã mẫu, dán toàn bộ tệp `may-chu/tao-game-worker.js`, bấm **Deploy**.
5. Vào Worker vừa tạo > **Settings > Variables and Secrets > Add**:
   - Loại **Secret**, tên `ANTHROPIC_API_KEY`, giá trị là khóa ở bước 1.
6. **Settings > Bindings > Add > KV namespace**: tên biến `SO_DEM`, chọn `so-dem-game-hoc`.
7. Chép địa chỉ Worker, dạng `https://tao-game-hoc.<tên-tài-khoản>.workers.dev`. Mở địa chỉ đó trên trình duyệt, thấy dòng có `"bat":true` là xong.

### 3. Gửi Claude địa chỉ Worker
Gửi địa chỉ `...workers.dev` (KHÔNG gửi khóa). Claude ghi vào trường `tao_game` của `tools/dong-goi/phien-ban.json` và `phien-ban.json`. Sau khi gộp, app của mọi Thầy Cô tự hiện phần **Tạo game ngay trong app** (không cần cài lại app).

### 4. (Không bắt buộc) Ghi mỗi lần tạo game vào Sổ Thầy Cô
1. Mở Apps Script của Sheet "Sổ Thầy Cô Game-học", dán lại `quan-ly/apps-script.gs` bản mới, Lưu.
2. **Cài đặt dự án > Thuộc tính tập lệnh**: thêm `KHOA_TAO_GAME`, giá trị là một chuỗi ngẫu nhiên dài (ít nhất 16 ký tự).
3. **Triển khai > Quản lý bản triển khai > bút chì > Phiên bản mới** (giữ nguyên URL).
4. Trong Worker, thêm hai biến thường: `SO_THAY_CO` = địa chỉ /exec của Sổ, `KHOA_SO` = chuỗi ở bước 2.
Sheet sẽ có trang **TaoGame**: giờ, mã máy, loại game, môn, lớp, số ảnh, số token, chi phí ước tính, kết quả. Không có ảnh, không có nội dung game.

## Chi phí và giới hạn

Ước tính với mô hình mặc định Claude Opus 5.5 (4 USD mỗi triệu token vào, 20 USD mỗi triệu token ra):

| Việc | Token vào | Token ra | Khoảng chi phí |
| --- | --- | --- | --- |
| Tạo một game, 3 ảnh trang sách | khoảng 25.000 | 8.000 đến 12.000 | 0,25 đến 0,35 USD (khoảng 7.000 đến 9.000 đồng) |
| Game 4 level, 12 ảnh | khoảng 45.000 | 12.000 đến 16.000 | 0,45 đến 0,55 USD |
| Nhờ sửa một lần | khoảng 25.000 | 6.000 đến 10.000 | 0,2 đến 0,3 USD |

Đổi biến `MO_HINH` thành `claude-sonnet-5-5` thì rẻ khoảng một nửa, chất lượng thấp hơn một chút. Số thật xem ở Console (Usage) hoặc trang TaoGame.

Giới hạn mặc định (đổi được trong **Settings > Variables** của Worker, không cần sửa mã):

| Biến | Mặc định | Ý nghĩa |
| --- | --- | --- |
| `GIOI_HAN_MAY` | 5 | Mỗi máy (điện thoại, máy tính) tạo hoặc sửa tối đa 5 lần mỗi ngày |
| `GIOI_HAN_NGAY` | 100 | Cả hệ thống tối đa 100 lần mỗi ngày |
| `GIOI_HAN_THANG_USD` | 100 | Chi phí ước tính chạm 100 USD thì tạm dừng tới tháng sau |
| `BAT` | (trống) | Đặt `0` để tắt ngay tạo game trong app; app quay về cách dán vào Claude |
| `MUC_NGHI` | medium | Mức suy nghĩ: low (nhanh, rẻ), medium, high (kỹ hơn, đắt hơn) |

Chống lạm dụng: máy chỉ nhận yêu cầu từ trang app (vietwise.github.io), chỉ làm game học theo Skill (không thành chatbot tự do), đếm theo máy, theo ngày, theo tháng, và trần chi tiêu của Console chặn lớp cuối. Mã máy có thể bị người rành kỹ thuật giả, nên hai lớp trần ngày và trần tháng là chỗ giữ tiền thật.

## Khi sửa Skill
Lời dặn cho Claude lấy từ `tao-game/he-thong.json` (SKILL.md, references, ví dụ), do `tools/dong-goi/dong_goi.py` dựng lại. Gộp vào main là máy tạo game dùng bản mới trong vòng 10 phút, không phải dán lại Worker.

## Kiểm thử đã chạy (13/12/2026)
- Worker chạy trong Node với Claude API, KV và Sổ giả lập: tạo game, sửa game, hết lượt (429), sai nguồn (403), thiếu ảnh (400), GET còn lượt, ghi chi phí tháng, ghi dòng Sổ.
- App (Playwright, 390 px và 1280 px, máy tạo game giả lập): phần Tạo game chỉ hiện khi có `tao_game`; báo thiếu ô; chọn 2 ảnh tự điền số ảnh; tạo game, lưu vào Game của tôi, mở game có đủ khối ghi nguồn; nhờ sửa ra bản "(đã sửa)"; không cuộn ngang.
- Chưa thử với Claude API thật (chờ khóa của chị) và chưa đo thời gian thật trên điện thoại.
