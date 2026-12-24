"""Chuyển chữ trên video (có kí hiệu toán) thành lời đọc tiếng Việt, và tạo giọng đọc bằng edge-tts."""
import re, unicodedata, os, hashlib, asyncio, ssl, subprocess, time

VOICE = os.environ.get('T8_VOICE', 'vi-VN-HoaiMyNeural')
RATE = os.environ.get('T8_RATE', '-5%')
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tts_cache')

LOW = {'x': 'ích', 'y': 'i', 'z': 'dét', 'a': 'a', 'b': 'bê', 'c': 'xê', 'd': 'đê', 'e': 'e', 'm': 'mờ', 'n': 'nờ',
       'k': 'ca', 't': 'tê', 'p': 'pê', 'q': 'quy', 'h': 'hát', 'r': 'e rờ', 's': 'ét', 'u': 'u', 'v': 'vê', 'f': 'ép', 'g': 'giê', 'l': 'e lờ', 'i': 'i', 'o': 'o', 'w': 'vê kép', 'j': 'gi'}
UP = {'A': 'A', 'B': 'Bê', 'C': 'Xê', 'D': 'Đê', 'E': 'E', 'F': 'Ép', 'G': 'Giê', 'H': 'Hát', 'I': 'I', 'K': 'Ca', 'L': 'E lờ',
      'M': 'Mờ', 'N': 'Nờ', 'O': 'O', 'P': 'Pê', 'Q': 'Quy', 'R': 'E rờ', 'S': 'Ét', 'T': 'Tê', 'U': 'U', 'V': 'Vê', 'X': 'Ích', 'Y': 'Y', 'Z': 'Dét', 'J': 'Gi', 'W': 'Vê kép'}
SUP = {'²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁰': '0', '¹': '1', '⁷': '7', '⁸': '8', '⁹': '9', 'ⁿ': 'n', 'ᵐ': 'm', '⁺': '+', '⁻': '-', 'ᵏ': 'k'}
SUB = {'₀': 'không', '₁': 'một', '₂': 'hai', '₃': 'ba', '₄': 'bốn'}
FRAC = {'½': 'một phần hai', '⅓': 'một phần ba', '¼': 'một phần tư', '¾': 'ba phần tư', '⅔': 'hai phần ba'}
OPS = {'+': 'cộng', '−': 'trừ', '-': 'trừ', '=': 'bằng', '·': 'nhân', '×': 'nhân', '≠': 'khác', '<': 'nhỏ hơn', '>': 'lớn hơn',
       '≤': 'nhỏ hơn hoặc bằng', '≥': 'lớn hơn hoặc bằng', '→': ', suy ra', '⇒': ', suy ra', '⇔': ', tương đương', '≈': 'xấp xỉ',
       '∥': 'song song với', '⊥': 'vuông góc với', '∽': 'đồng dạng với', '~': 'đồng dạng với', '±': 'cộng trừ', ':': 'chia', '÷': 'chia', '/': 'phần'}
MATHCH = set('₀₁₂₃₄0123456789²³⁴⁵⁶⁰¹⁷⁸⁹ⁿᵐ⁺⁻ᵏ½⅓¼¾⅔+−=·×≠<>≤≥√π°%∠△∆∥⊥∽≈()[]/\'′^')
VN = re.compile(r'[àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]', re.I)
STOPW = {'ba','ca','tam','an','em','cm','mm','dm','km','kg','ml','ha','bac','cab','by','ac','ab'}
STOPW -= {'ab','ac'}
STOPW |= {'xen','to','va','bi','co','ma','an','khi','cho'}
WORDS_LATIN = {'cm', 'm', 'km', 'dm', 'mm', 'kg', 'g', 'h', 'ha', 'l', 'ml'}
UNITS = {'cm': 'xăng ti mét', 'mm': 'mi li mét', 'dm': 'đề xi mét', 'km': 'ki lô mét', 'kg': 'ki lô gam', 'ml': 'mi li lít',
         'cm²': 'xăng ti mét vuông', 'm²': 'mét vuông', 'cm³': 'xăng ti mét khối', 'm³': 'mét khối', 'dm³': 'đề xi mét khối', 'km/h': 'ki lô mét trên giờ'}
SPECIAL = {'Sxq': 'diện tích xung quanh', 'Stp': 'diện tích toàn phần', 'S đáy': 'diện tích đáy', 'V': 'thể tích', 'P(A)': 'Pê của A',
           'Oy': 'trục O y', 'Ox': 'trục O ích', 'Oxy': 'O ích y', 'HĐT': 'hằng đẳng thức', 'ƯCLN': 'ước chung lớn nhất',
           'đpcm': 'điều phải chứng minh', 'BCNN': 'bội chung nhỏ nhất', 'ĐKXĐ': 'điều kiện xác định', 'TN': 'trắc nghiệm', 'SGK': 'sách giáo khoa'}


def is_mathy(tok):
    if not tok: return False
    tok = tok.strip('()[]')
    if not tok: return False
    if tok in SPECIAL or tok in UNITS: return True
    if VN.search(tok): return False
    if tok.lower() in STOPW: return False
    if any(c in MATHCH for c in tok): return True
    if re.fullmatch(r'[A-Z]{1,4}[\'′]*', tok): return True
    if tok.lower() in STOPW: return False
    if re.fullmatch(r'[a-z]', tok): return True
    if re.fullmatch(r'[xyz]{1,3}|[abc]{2,3}|[abck][xyz]{1,2}|[xyz][abc]', tok): return True
    return False


def sup_read(base_is_group, s):
    if s == '2': return 'bình phương'
    if s == '3': return 'lập phương'
    s = re.sub(r'[a-z]', lambda m: ' ' + LOW[m.group(0)] + ' ', s)
    s = s.replace('+', ' cộng ').replace('-', ' trừ ')
    s = re.sub(r'\s+', ' ', s).strip()
    return 'mũ ' + s


def read_math(tok, lead=False):
    """Đọc một cụm kí hiệu toán (không có khoảng trắng)."""
    if tok in SPECIAL: return SPECIAL[tok]
    if tok in UNITS: return UNITS[tok]
    st = tok.strip('()[]')
    if st in UNITS: return UNITS[st]
    if st in SPECIAL: return SPECIAL[st]
    tok = unicodedata.normalize('NFD', tok) if re.search(r'[ÂĈÊÔĜĤŜ]', tok) else tok
    out = []; i = 0; n = len(tok)
    prev = ''  # loại phần tử trước: num, var, close, op
    while i < n:
        c = tok[i]
        if i + 1 < n and tok[i + 1] == '\u0302' and c.isalpha():
            out.append('góc ' + UP.get(c, c)); i += 2; prev = 'var'; continue
        if False:
            out.append('góc ' + {'Â': 'A', 'Ê': 'E', 'Ô': 'O'}[c]); i += 1; prev = 'var'; continue
        if c in '0123456789':
            m = re.match(r'\d+(?:[.,]\d+)*', tok[i:]); num = m.group(0)
            if re.fullmatch(r'\d{1,3}(\.\d{3})+', num): num = num.replace('.', '')
            out.append(num.replace(',', ' phẩy ').replace('.', ' phẩy ')); i += len(m.group(0)); prev = 'num'
            # đơn vị dính liền
            mu = re.match(r'(cm²|m²|cm³|m³|dm³|cm|mm|dm|km/h|km|kg|ml)(?![a-zA-Z])', tok[i:])
            if mu: out.append(UNITS[mu.group(1)]); i += len(mu.group(1)); prev = 'var'
            continue
        if c in SUB:
            out.append(SUB[c]); i += 1; prev = 'var'; continue
        if c in SUP:
            j = i; s = ''
            while j < n and tok[j] in SUP: s += SUP[tok[j]]; j += 1
            out.append(('tất cả ' if prev == 'close' else '') + sup_read(prev == 'close', s)); i = j; prev = 'var'; continue
        if c == '^':
            m = re.match(r'\^(\d+|[a-z])', tok[i:])
            if m: out.append(sup_read(False, m.group(1))); i += len(m.group(0)); prev = 'var'; continue
            i += 1; continue
        if c in FRAC: out.append(FRAC[c]); i += 1; prev = 'num'; continue
        if c in 'xyztabcdmnkpqhsefg' and c.islower():
            out.append(LOW.get(c, c)); i += 1; prev = 'var'; continue
        if c.isalpha() and c.isupper():
            nm = UP.get(c, c); i += 1
            while i < n and tok[i] in "'′": nm += ' phẩy'; i += 1
            out.append(nm); prev = 'var'; continue
        if c in "'′": out.append('phẩy'); i += 1; continue
        if c == '√': out.append('căn bậc hai của'); i += 1; prev = 'op'; continue
        if c == 'π': out.append('pi'); i += 1; prev = 'var'; continue
        if c == '°': out.append('độ'); i += 1; prev = 'var'; continue
        if c == '%': out.append('phần trăm'); i += 1; prev = 'var'; continue
        if c == '∠': out.append('góc'); i += 1; prev = 'op'; continue
        if c in '△∆': out.append('tam giác'); i += 1; prev = 'op'; continue
        if c == '(':
            pc = tok[i - 1] if i else ''
            if pc in 'fgP' and pc: out.append('của')
            elif pc.isupper() and (i == 1 or not tok[i - 2].isalpha()): out.append('có tọa độ')
            elif prev in ('var', 'close', 'num') and out: out.append(', nhân')
            i += 1; prev = 'op'; continue
        if c == ')':
            i += 1; prev = 'close'; continue
        if c in '[]': i += 1; continue
        if c == '-' and prev == 'num' and i + 1 < n and tok[i + 1] in '0123456789':
            out.append(','); i += 1; prev = 'op'; continue
        if c in '−-' and (prev in ('', 'op') ):
            out.append('âm'); i += 1; prev = 'op'; continue
        if c in OPS:
            out.append(OPS[c]); i += 1; prev = 'op'; continue
        if c == ';': out.append(','); i += 1; prev = 'op'; continue
        if c == ',': out.append(','); i += 1; prev = 'op'; continue
        out.append(c); i += 1; prev = 'var'
    return ' '.join(out)


PRE = [('ax + by', 'a x + b y'), ('− Sx', '− S x'), ('= −½', '= âm ½'), (')/(2a)', '), tất cả chia 2a'), (')/2 ', '), tất cả chia 2 '), ('sin²', 'sin bình phương '), ('cos²', 'cô sin bình phương '), ('Δ′', ' đen ta phẩy '), ('Δ', ' đen ta '), ('∛', ' căn bậc ba của '), ('α', ' an pha '),
       ('n(Ω)', 'nờ của ô mê ga'), ('n(E)', 'nờ của E'), ('Ω', ' ô mê ga '), ('sđ ', 'số đo '), ('OO′', 'O O phẩy'), ('∠', ' góc ')]
def speak(s):
    """Chuyển một dòng chữ trên video thành câu đọc."""
    for k, v in PRE: s = s.replace(k, v)
    s = re.sub(r'\bcos\b', 'cô sin', s); s = re.sub(r'\btan\b', 'tang', s); s = re.sub(r'\bcot\b', 'cô tang', s)
    s = s.replace("√(", '√ (').replace('n/360', 'nờ phần 360').replace('n/180', 'nờ phần 180')
    s = s.replace('…', '...').replace('–', ',').replace('—', ',').replace('•', '').replace('"', '').replace('“', '').replace('”', '')
    for k, v in FRAC.items(): s = s.replace(k, ' ' + v + ' ')
    s = s.replace('S đáy', 'Sđáy')
    s = re.sub(r'\bc\.g\.c\b', 'cạnh góc cạnh', s); s = re.sub(r'\bc\.c\.c\b', 'cạnh cạnh cạnh', s); s = re.sub(r'\bg\.g\b', 'góc góc', s)
    s = re.sub(r'(\d) (\d{3})\b', r'\1\2', s)
    toks = re.findall(r'\S+', s)
    res = []; prev_math = False
    for idx, t in enumerate(toks):
        # tách dấu câu cuối
        if t == '→' and idx and idx + 1 < len(toks) and re.fullmatch(r'[A-Z]', toks[idx - 1]) and re.fullmatch(r'[A-Z][.,]?', toks[idx + 1]):
            res.append('đến'); continue
        if t.startswith('(') and res and toks[idx - 1] not in OPS: res[-1] = res[-1].rstrip(',') + ','
        if t in OPS and len(t) == 1:
            if t == ':' and not prev_math: res.append(':'); continue
            if t in '−-' and not prev_math: res.append('âm'); prev_math = True; continue
            res.append(OPS[t]); prev_math = True; continue
        if re.fullmatch(r'[A-Z]\u0302', unicodedata.normalize('NFD', t.rstrip('.,;:!?'))):
            res.append(read_math(t.rstrip('.,;:!?')) + t[len(t.rstrip('.,;:!?')):]); prev_math = True; continue
        m = re.match(r'^(.*?)([.,;:!?]*)$', t); core, punct = m.group(1), m.group(2)
        if core == 'Sđáy': res.append('diện tích đáy' + punct); prev_math = True; continue
        if core in OPS and len(core) == 1:
            if core == ':' and not prev_math: res.append(':'); continue
            if core in '−-' and not prev_math: res.append('âm' + punct); prev_math = True; continue
            res.append(OPS[core] + punct); prev_math = True; continue
        if core in ('m', 'g') and prev_math and res and re.search(r'\d$', res[-1]):
            res.append({'m': 'mét', 'g': 'gam'}[core] + punct); continue
        if core.lower() in UNITS and prev_math: res.append(UNITS[core.lower()] + punct); continue
        if is_mathy(core):
            # dấu phẩy thập phân đã nằm trong core; dấu ':' cuối là dấu câu
            r = read_math(core)
            res.append(r + (',' if punct in (':', ';') else punct)); prev_math = True
        else:
            res.append(t.replace('(', '').replace(')', '').replace('[', '').replace(']', '')); prev_math = False
    out = ' '.join(res)
    out = re.sub(r'\s+([,.;!?])', r'\1', out); out = re.sub(r',\s*,', ',', out); out = re.sub(r'\s+', ' ', out).strip()
    out = re.sub(r'^,\s*', '', out)
    return out


def _ctx():
    return ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt')) if os.path.exists(os.path.expanduser('~/.ccr/ca-bundle.crt')) else None


def tts(text, voice=VOICE, rate=RATE):
    """Tạo (hoặc lấy từ bộ đệm) file mp3 cho câu; trả về (đường dẫn, độ dài giây)."""
    os.makedirs(CACHE, exist_ok=True)
    h = hashlib.sha1((voice + '|' + rate + '|' + text).encode()).hexdigest()[:16]
    out = os.path.join(CACHE, h + '.mp3')
    if not (os.path.exists(out) and os.path.getsize(out) > 1000):
        import edge_tts, edge_tts.network as N, edge_tts.communicate as C
        ctx = _ctx()
        if ctx: N.SSL_CTX = ctx; C.SSL_CTX = ctx
        proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
        last = None
        for k in range(8):
            try:
                asyncio.run(edge_tts.Communicate(text, voice, rate=rate, proxy=proxy).save(out + '.tmp'))
                if os.path.getsize(out + '.tmp') > 1000: os.replace(out + '.tmp', out); break
            except Exception as e:
                last = e
            time.sleep(1.5 + k)
        else:
            raise RuntimeError('TTS lỗi: %s (%s)' % (text, last))
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]).decode().strip())
    return out, d


if __name__ == '__main__':
    import sys
    from scripts import SCRIPTS
    for lid, S in SCRIPTS.items():
        if len(sys.argv) > 1 and lid not in sys.argv[1:]: continue
        for st in S:
            k = st[0]
            lines = []
            if k == 'title': lines = [st[1]]
            elif k in ('text', 'formula'): lines = [st[1]] + list(st[2])
            elif k == 'example': lines = [st[1]] + list(st[2])
            elif k == 'summary': lines = list(st[1])
            for l in lines: print(lid, '|', l, '\n      =>', speak(l))
