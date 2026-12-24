// TuHocToan.exe: mở app Tự học Toán (lớp 8, lớp 9) bằng trình duyệt mặc định, chạy hoàn toàn offline.
// Máy chủ chỉ nghe trên 127.0.0.1:38360 và tự thoát khi trang đóng khoảng 20 giây.
// Trong lúc chạy còn nghe ở cổng của Toan8.exe (38358) và Toan9.exe (38359), chỉ để trang chép tiến độ cũ sang.
package main

import (
	"embed"
	"io/fs"
	"net"
	"net/http"
	"os/exec"
	"runtime"
	"sync/atomic"
	"time"
)

//go:embed TuHocToan.html
var page []byte

//go:embed videos
var videos embed.FS

const addr = "127.0.0.1:38360"
const url = "http://" + addr + "/"

// Cổng của bản exe cũ và lớp tương ứng
var cu = map[string]string{"127.0.0.1:38358": "8", "127.0.0.1:38359": "9"}

// Trang ẩn đọc tiến độ lưu ở cổng cũ và chỉ gửi cho app ở cổng mới
const chuyen = `<!DOCTYPE html><meta charset="utf-8"><script>
var d={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);d[k]=localStorage.getItem(k);}
parent.postMessage({tuhoctoan:d},'http://` + addr + `');
</script>`

func openBrowser(u string) {
	switch runtime.GOOS {
	case "windows":
		exec.Command("rundll32", "url.dll,FileProtocolHandler", u).Start()
	case "darwin":
		exec.Command("open", u).Start()
	default:
		exec.Command("xdg-open", u).Start()
	}
}

func ngheCongCu(a, lop string) {
	ln, err := net.Listen("tcp", a)
	if err != nil { // bản exe cũ đang chạy: lần mở sau sẽ chép tiếp
		return
	}
	mux := http.NewServeMux()
	mux.HandleFunc("/chuyen", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		w.Write([]byte(chuyen))
	})
	mux.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		http.Redirect(w, r, url+"?lop="+lop, http.StatusFound)
	})
	http.Serve(ln, mux)
}

func main() {
	ln, err := net.Listen("tcp", addr)
	if err != nil { // đã có một bản đang chạy: chỉ mở lại trang
		openBrowser(url)
		return
	}
	for a, lop := range cu {
		go ngheCongCu(a, lop)
	}
	var last atomic.Int64
	last.Store(time.Now().Unix())
	mux := http.NewServeMux()
	mux.HandleFunc("/ping", func(w http.ResponseWriter, r *http.Request) {
		last.Store(time.Now().Unix())
		w.WriteHeader(204)
	})
	sub, _ := fs.Sub(videos, "videos")
	mux.Handle("/videos/", http.StripPrefix("/videos/", http.FileServer(http.FS(sub))))
	mux.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		last.Store(time.Now().Unix())
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		w.Write(page)
	})
	go func() {
		start := time.Now()
		for range time.Tick(2 * time.Second) {
			idle := time.Now().Unix() - last.Load()
			if time.Since(start) > 60*time.Second && idle > 20 {
				ln.Close()
				return
			}
		}
	}()
	openBrowser(url)
	http.Serve(ln, mux)
}
