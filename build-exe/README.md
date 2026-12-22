# Đóng gói Toan8.exe

1. `python3 toan8/tools/build_data.py` — sinh dữ liệu bài học.
2. `python3 toan8/tools/bundle.py` — gộp thành `dist/Toan8.html`.
3. Trong thư mục này:
   ```
   cp ../dist/Toan8.html . && rm -rf videos && cp -r ../toan8/videos .
   GOOS=windows GOARCH=amd64 go build -ldflags "-s -w -H windowsgui" -o ../dist/Toan8.exe
   GOOS=windows GOARCH=386   go build -ldflags "-s -w -H windowsgui" -o ../dist/Toan8-32bit.exe
   ```
Chương trình mở trang bằng trình duyệt mặc định, chỉ nghe trên 127.0.0.1:38358, tự thoát sau khi trang đóng khoảng 20 giây.
