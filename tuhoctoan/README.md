# Tự học Toán (lớp 8 và lớp 9)

Một app cho cả hai lớp, bộ sách Kết nối tri thức. Tác giả: GV. Lê Minh Du Tử.

- Dùng ngay: `dist/TuHocToan.exe` (Windows, đã kèm video), hoặc `dist/TuHocToan.html` đặt cạnh thư mục `videos/lop8`, `videos/lop9`.
- `tuhoctoan/` chỉ là phần vỏ: trang chọn lớp, nút đổi lớp, tùy chỉnh và khóa Gemini dùng chung. Nội dung và mã từng lớp vẫn ở `toan8/` và `toan9/`; sửa ở đó rồi gộp lại.
- Địa chỉ trang: `?lop=8#/bai/b5`. Link cũ không có `?lop` được hiểu là Toán 8.
- Tiến độ dùng đúng tên khóa localStorage của hai trang cũ (`toan8.v2.*`, `toan9.v1.*`), nên không mất khi thay trang cũ bằng app này ở cùng tên miền.
- Gộp: `python3 tuhoctoan/tools/bundle.py`. Đóng gói exe: xem `build-exe-chung/README.md`.
- Số phiên bản và nhật kí: `THT.ver` trong `tuhoctoan/js/vo.js`.
