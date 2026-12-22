"""Lõi sinh ngân hàng câu hỏi theo mẫu: mỗi "mẫu" là hàm g(r) trả về một bài toán có đáp án tính sẵn.
Từ một mẫu sinh được câu trắc nghiệm 4 đáp án, câu đúng/sai và (nếu đáp án là số) câu trả lời ngắn."""
import random, math
from fractions import Fraction as Fr

def N(x, paren=False):
    """Số → LaTeX kiểu Việt Nam (dấu phẩy thập phân)."""
    if isinstance(x, Fr):
        if x.denominator == 1: x = x.numerator
        elif x.denominator in (2, 4): x = float(x)
        else:
            s = ('-' if x < 0 else '') + r'\dfrac{%d}{%d}' % (abs(x.numerator), x.denominator)
            return '(' + s + ')' if paren and x < 0 else s
    if isinstance(x, float):
        x = round(x, 4)
        if abs(x - round(x)) < 1e-9: x = int(round(x))
    s = str(x).replace('.', '{,}')
    return '(' + s + ')' if paren and x < 0 else s

def term(c, mono, first=False):
    if c == 0: return ''
    sg = '-' if c < 0 else ('' if first else '+')
    a = abs(c)
    if mono and a == 1: return sg + mono
    return sg + N(a) + mono

def poly(cs, var='x'):
    """cs: hệ số từ bậc cao xuống bậc 0."""
    n = len(cs) - 1; out = ''
    for i, c in enumerate(cs):
        d = n - i; mono = var + ('^%d' % d if d > 1 else '') if d > 0 else ''
        out += term(c, mono, out == '')
    return out or '0'

def lin(a, b, var='x'): return poly([a, b], var)

def nz(r, lo, hi):
    while True:
        v = r.randint(lo, hi)
        if v: return v

def num_wrong(v, extra=(), r=None, allow_neg=False):
    """Các đáp án nhiễu dạng số, khác nhau và khác đáp án đúng."""
    cands = list(extra) + [v + 1, v - 1, v + 2, -v, 2 * v, v + 10, v - 2, v * 3, v + 3, v + 5]
    out = []
    for c in cands:
        if isinstance(c, float):
            c = round(c, 4)
            if abs(c * 100 - round(c * 100)) > 1e-6: c = Fr(c).limit_denominator(1000)
        if abs(c - v) < 1e-9 or any(abs(c - o) < 1e-9 for o in out): continue
        if v > 0 and c <= 0 and not allow_neg: continue
        out.append(c)
        if len(out) == 3: break
    return out

class Bank:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.mc, self.tf, self.sa = [], [], []
        self.keys = set()
        self.neg = True

    def _add(self, lst, key, item):
        if key in self.keys: return False
        self.keys.add(key); lst.append(item); return True

    def mc_from(self, p):
        r = self.r
        if p.get('num') is not None:
            a = '$' + N(p['num']) + (p.get('unit') or '') + '$'
            wr = ['$' + N(w) + (p.get('unit') or '') + '$' for w in num_wrong(p['num'], p.get('wrong', []), allow_neg=self.neg)]
        else:
            a = p['a']; wr = [w for w in p['wrong'] if w != a][:3]
        if len(set(wr + [a])) < 4: return False
        ch = wr + [a]; r.shuffle(ch)
        return self._add(self.mc, 'mc|' + p['q'], dict(t='mc', q=p['q'], c=ch, a=ch.index(a), e=p.get('e', '')))

    def tf_from(self, p):
        r = self.r
        if 'stmt' in p:  # mệnh đề sẵn
            return self._add(self.tf, 'tf|' + p['stmt'], dict(t='tf', q=p['stmt'], a=p['truth'], e=p.get('e', '')))
        truth = r.random() < .5
        if p.get('num') is not None:
            shown = p['num'] if truth else num_wrong(p['num'], p.get('wrong', []), allow_neg=self.neg)[r.randint(0, 1)]
            s = '$' + N(shown) + (p.get('unit') or '') + '$'
        else:
            s = p['a'] if truth else r.choice(p['wrong'][:2])
        base = p['q'].rstrip('?.: ')
        q = (base + ' ' + s + '.') if base.endswith(('là', 'bằng', 'được', 'dài', 'hết', 'có')) else (base + ' — kết quả là ' + s + '.')
        return self._add(self.tf, 'tf|' + q, dict(t='tf', q=q, a=truth, e=p.get('e', '')))

    def sa_from(self, p):
        if p.get('num') is None: return False
        v = p['num']; q = p['q']; tol = None
        if isinstance(v, Fr):
            if v.denominator == 1: v = int(v)
            else:
                fv = float(v)
                if abs(fv * 100 - round(fv * 100)) > 1e-6:
                    q += ' (ghi phân số dạng a/b hoặc số thập phân làm tròn đến hàng phần trăm)'; tol = 0.006
                v = round(fv, 4)
        item = dict(t='num', q=q, a=v, e=p.get('e', ''))
        if tol: item['tol'] = tol
        return self._add(self.sa, 'sa|' + p['q'], item)

    def fill(self, gens, mc=50, tf=30, sa=20, fixed_mc=(), fixed_tf=(), tries=20000, caps=(5, 4, 3)):
        """Mỗi mẫu chỉ được góp tối đa caps[k] câu cho mỗi phần; thiếu thì nới dần giới hạn."""
        for q in fixed_mc:
            if len(self.mc) < mc: self._add(self.mc, 'mc|' + q['q'], q)
        for q in fixed_tf:
            if len(self.tf) < tf: self._add(self.tf, 'tf|' + q['q'], q)
        target = dict(mc=mc, tf=tf, sa=sa); L = dict(mc=self.mc, tf=self.tf, sa=self.sa)
        cnt = {}; cap = dict(zip(('mc', 'tf', 'sa'), caps)); self.usage = cnt
        k = 0; stall = 0
        while any(len(L[x]) < target[x] for x in L) and k < tries:
            g = gens[k % len(gens)]; k += 1; stall += 1
            if stall > 40 * len(gens):  # không còn thêm được: nới giới hạn
                for x in cap: cap[x] += 1
                stall = 0
            p = g(self.r)
            if p is None: continue
            kinds = ['tf'] if 'stmt' in p else [x for x in ('mc', 'tf', 'sa') if not (x == 'sa' and p.get('num') is None)]
            kinds = [x for x in kinds if len(L[x]) < target[x] and cnt.get((g.__name__, x), 0) < cap[x]]
            if not kinds: continue
            x = min(kinds, key=lambda y: len(L[y]) / target[y])
            if getattr(self, x + '_from')(p):
                cnt[(g.__name__, x)] = cnt.get((g.__name__, x), 0) + 1; stall = 0
        assert all(len(L[x]) >= target[x] for x in L), {x: len(L[x]) for x in L}
        self.maxcap = cap
        return dict(mc=self.mc[:mc], tf=self.tf[:tf], sa=self.sa[:sa])
