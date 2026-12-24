# Đóng gói TuHocToan.exe

1. `python3 toan8/tools/build_data.py` và `python3 toan9/tools/build_data.py`: sinh dữ liệu bài học.
2. `python3 tuhoctoan/tools/bundle.py`: gộp thành `dist/TuHocToan.html`.
3. Trong thư mục này:

   ```
   cp ../dist/TuHocToan.html . && rm -rf videos && mkdir videos
   cp -r ../toan8/videos videos/lop8 && cp -r ../toan9/videos videos/lop9
   GOOS=windows GOARCH=amd64 go build -ldflags "-s -w -H windowsgui" -o ../dist/TuHocToan.exe
   GOOS=windows GOARCH=386   go build -ldflags "-s -w -H windowsgui" -o ../dist/TuHocToan-32bit.exe
   ```

Chương trình nghe trên 127.0.0.1:38360, tự thoát sau khi trang đóng khoảng 20 giây. Lần mở đầu, app chép tiến độ đã lưu của `Toan8.exe` (cổng 38358) và `Toan9.exe` (cổng 38359) sang.
