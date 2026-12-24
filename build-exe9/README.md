# Đóng gói Toan9.exe

1. `python3 toan9/tools/build_data.py` — sinh dữ liệu bài học.
2. `python3 toan9/tools/bundle.py` — gộp thành `dist/Toan9.html`.
3. Trong thư mục này:
   ```
   cp ../dist/Toan9.html . && rm -rf videos && cp -r ../toan9/videos .
   GOOS=windows GOARCH=amd64 go build -ldflags "-s -w -H windowsgui" -o ../dist/Toan9.exe
   GOOS=windows GOARCH=386   go build -ldflags "-s -w -H windowsgui" -o ../dist/Toan9-32bit.exe
   ```
Chương trình mở trang bằng trình duyệt mặc định, chỉ nghe trên 127.0.0.1:38359, tự thoát sau khi trang đóng khoảng 20 giây.
