# Quản lý Game-học: Sổ Thầy Cô

Từ 11/12/2026 phần quản lý **nằm ngay trong app Trợ lý Game-học**, chỉ người quản lý mở được. App vẫn **miễn phí vĩnh viễn** cho Thầy Cô: không mã kích hoạt, không thu phí. Thầy Cô không thấy nút hay dữ liệu nào của phần này.

## Cách chị mở
1. Mở app Trợ lý Game-học (https://vietwise.github.io/Vietwise-TL-game-hoa-cho-GV/ hoặc biểu tượng trên màn hình chính).
2. Chạm **5 lần liền** vào logo cuốn sách ở đầu app. Hoặc mở địa chỉ app có đuôi `#quan-ly`. Địa chỉ cũ `/quan-ly/` cũng tự chuyển về đây.
3. Gõ **mã quản lý** (thuộc tính `MA_QUAN_LY` trong Apps Script), bấm **Mở**.
4. Ô **Nhớ máy này** đã đánh dấu sẵn. Mỗi máy của chị chỉ gõ mã **một lần**: từ đó mở app là vào thẳng bản của chủ app, không hỏi mã. Bấm **Về app** để xem bản Thầy Cô; nút nhỏ **Quản lý** ở đầu app để vào lại. Máy mượn thì bỏ dấu ô này. **Khoá lại** xoá mã và bản lưu trên máy.

Máy nào đã nhớ mã ở app quản lý cũ (cùng trình duyệt) thì mở thẳng, không phải gõ lại.

## Bảo mật
- Trang app công khai nhưng không chứa dữ liệu Thầy Cô. Danh sách chỉ về máy khi Apps Script trên máy chủ Google thấy đúng `MA_QUAN_LY` (ít nhất 12 ký tự).
- Sai mã 3 lần thì app bắt chờ vài giây mới cho thử tiếp.
- Không đánh dấu "Nhớ trên máy này" thì mã và danh sách chỉ nằm trong trang đang mở, đóng là mất.

## Luồng dữ liệu
1. Thầy Cô mở Trợ lý Game-học. Thẻ **Hướng dẫn** có phiếu **Thầy Cô đăng ký** (họ tên, trường, tỉnh, cấp, môn, Zalo hoặc email, ô đồng ý). Thẻ **Giao việc** có dải nhắc đăng ký, Thầy Cô ẩn được.
2. Mỗi lần mở app (tối đa 30 phút một lần) app gửi số liệu ẩn danh: mã máy ngẫu nhiên, số game đã lưu, phiên bản Skill đã tải, loại máy. Thầy Cô tắt được bằng ô "Cho phép gửi các con số này".
3. Khu Quản lý đọc hai trang `DangKy` và `SuDung`, ghép theo mã máy. Trạng thái và ghi chú chị sửa được ghi lại vào Sheet.

## Mã nguồn
- Khu Quản lý: `tools/dong-goi/quan_ly_chu_app.py`, được `dung_trang_dau.py` chèn vào `index.html` ở gốc repo.
- Apps Script: `apps-script.gs` (tạo Sheet, dán mã, đặt `MA_QUAN_LY`, triển khai ứng dụng web; làm theo chú thích đầu tệp). Địa chỉ `/exec` ghi ở trường `so_thay_co` của `tools/dong-goi/phien-ban.json`. Chưa có trường đó thì app không hiện phiếu, không gửi gì, khu Quản lý không mở được.
- Ảnh logo vàng `logo-vang-*.png` giữ lại cho máy đã cài app quản lý cũ.

## Kiểm thử đã chạy (11/12/2026)
Playwright, khổ 390 px và 1280 px, Apps Script giả lập: Thầy Cô không thấy nút Quản lý; chạm logo 5 lần mở hộp mã; sai mã bị từ chối, không hiện dữ liệu; đúng mã hiện Tổng quan và danh sách; sửa trạng thái, ghi chú gửi về Sheet; tên chứa thẻ HTML hiện thành chữ, không chạy; "Nhớ trên máy này" hiện nút Quản lý; Khoá lại xoá mã và bản lưu; đuôi `#quan-ly` mở thẳng; không cuộn ngang ở 390 px; không lỗi JavaScript.
