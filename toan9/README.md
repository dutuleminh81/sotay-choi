# Tự học Toán 9 – Kết nối tri thức

Mở `toan9/index.html` (hoặc bản gộp `dist/Toan9.html`, hoặc `dist/Toan9.exe` trên Windows). Không cần mạng.

- Nội dung: `toan9/content/chN.py` (tự soạn). Sửa xong chạy `python3 toan9/tools/build_data.py` để sinh `toan9/data/lessons.js` (có kiểm tra đáp án, dấu `$`).
- Mô hình 3D: `toan9/js/models3d.js` (three.js đóng gói sẵn ở `toan9/vendor/three`).
- Gộp một file: `python3 toan9/tools/bundle.py`. Đóng gói exe: xem `build-exe9/README.md`.
- Ngân hàng 100 câu mỗi bài: các mẫu ở `toan9/content/gen/g9a.py`, `g9b.py`, `g9c.py`; xem thử bằng `python3 chk.py g9a -v` trong thư mục đó.
- Video lý thuyết: `toan9/video/scripts.py` (kịch bản), `engine.py` (Manim, chạy `LESSON=b1 manim -r 1280,720 --frame_rate 15 engine.py Lesson`), `speech.py` (giọng đọc edge-tts).
