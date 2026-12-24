"""Gộp toan9/ thành một file HTML duy nhất: dist/Toan9.html (chạy offline)."""
import base64, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]
DIST = ROOT.parent / 'dist'; DIST.mkdir(exist_ok=True)
html = (ROOT / 'index.html').read_text(encoding='utf-8')
def css_inline(path):
    css = path.read_text(encoding='utf-8')
    def font(m):
        u = m.group(1).strip('\'"')
        if not u.endswith('.woff2'): return 'url()'
        f = path.parent / u
        return 'url(data:font/woff2;base64,' + base64.b64encode(f.read_bytes()).decode() + ')'
    css = re.sub(r'url\(([^)]+)\)', font, css)
    return css
def rep_css(m):
    return '<style>' + css_inline(ROOT / m.group(1)) + '</style>'
def rep_js(m):
    js = (ROOT / m.group(1)).read_text(encoding='utf-8').replace('</script', '<\\/script')
    return '<script>' + js + '</script>'
html = re.sub(r'<link rel="stylesheet" href="([^"]+)">', rep_css, html)
html = re.sub(r'<script src="([^"]+)"></script>', rep_js, html)
out = DIST / 'Toan9.html'
out.write_text(html, encoding='utf-8')
print(out, round(out.stat().st_size / 1024), 'KB')
