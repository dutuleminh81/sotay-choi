// Toan9.exe: mở trang Tự học Toán 9 bằng trình duyệt mặc định, chạy hoàn toàn offline.
// Máy chủ chỉ nghe trên 127.0.0.1:38359 và tự thoát khi trang đóng khoảng 20 giây.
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

//go:embed Toan9.html
var page []byte

//go:embed videos
var videos embed.FS

const addr = "127.0.0.1:38359"
const url = "http://" + addr + "/"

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

func main() {
	ln, err := net.Listen("tcp", addr)
	if err != nil { // đã có một bản đang chạy: chỉ mở lại trang
		openBrowser(url)
		return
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
