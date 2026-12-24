"""Gộp Toán 8 và Toán 9 thành một file: dist/TuHocToan.html (chạy offline).
Mã của từng lớp nằm trong thẻ script type="text/plain"; js/vo.js chỉ chạy phần của lớp được chọn."""
import base64, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[2]
APP = ROOT / 'tuhoctoan'
DIST = ROOT / 'dist'; DIST.mkdir(exist_ok=True)
# Các tệp vỏ lấy từ toan8/ cho cả hai lớp, nên hai bên phải giống nhau
CHUNG = ['vendor/katex/katex.min.js', 'vendor/katex/auto-render.min.js', 'vendor/three/three.min.js']
for f in CHUNG + ['vendor/katex/katex.min.css', 'css/app.css', 'css/book.css', 'css/ui.css']:
    if (ROOT / 'toan8' / f).read_bytes() != (ROOT / 'toan9' / f).read_bytes():
        raise SystemExit(f'{f} của toan8 và toan9 khác nhau: cần sửa cho giống trước khi gộp')
vo = (APP / 'js/vo.js').read_text(encoding='utf-8')
RIENG = re.findall(r"'([^']+)'", re.search(r'var RIENG=\[(.*?)\]', vo).group(1))

def css_inline(m):
    path = (APP / m.group(1)).resolve()
    def font(u):
        u = u.group(1).strip('\'"')
        if not u.endswith('.woff2'): return 'url()'
        return 'url(data:font/woff2;base64,' + base64.b64encode((path.parent / u).read_bytes()).decode() + ')'
    return '<style>' + re.sub(r'url\(([^)]+)\)', font, path.read_text(encoding='utf-8')) + '</style>'
def js(path):
    return path.read_text(encoding='utf-8').replace('</script', '<\\/script')

html = (APP / 'index.html').read_text(encoding='utf-8')
html = re.sub(r'<link rel="stylesheet" href="([^"]+)">', css_inline, html)
tep = ['toan8/' + f for f in CHUNG] + [f'toan{n}/{f}' for n in (8, 9) for f in RIENG]
khoi = ''.join(f'<script type="text/plain" data-tep="{t}">{js(ROOT / t)}</script>\n' for t in tep)
html = html.replace('<script src="js/vo.js"></script>', khoi + '<script>' + js(APP / 'js/vo.js') + '</script>')
out = DIST / 'TuHocToan.html'
out.write_text(html, encoding='utf-8')
print(out, round(out.stat().st_size / 1024), 'KB')
