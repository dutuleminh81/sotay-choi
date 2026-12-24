"""Tiện ích viết mẫu câu hỏi Toán 9."""
from core import *
from math import gcd, isqrt, pi, sin, cos, tan, radians, sqrt
def reg(G):
    """@g('b1'): đăng kí một mẫu cho bài b1, tự đặt tên riêng cho từng mẫu."""
    def g(lid):
        def deco(f):
            G.setdefault(lid, []).append(f); f.__name__ = '%s_%d' % (lid, len(G[lid])); return f
        return deco
    return g
def Q(q, num, wrong=(), e='', unit=None): return dict(q=q, num=num, wrong=list(wrong), e=e, unit=unit)
def A(q, a, wrong, e=''): return dict(q=q, a=a, wrong=list(wrong), e=e)
def S(stmt, truth, e=''): return dict(stmt=stmt, truth=truth, e=e)
def D(s): return '$' + s + '$'
def xy(a, b): return term(a, 'x', True) + term(b, 'y', a == 0)
def cs(l1, l2): return r'\begin{cases}%s\\%s\end{cases}' % (l1, l2)
def sysx(a, b, c, d, e, f): return cs('%s=%s' % (xy(a, b), N(c)), '%s=%s' % (xy(d, e), N(f)))
def pr(x, y): return '$(%s;%s)$' % (N(x), N(y))
def simp(n):
    """n = k²·m, m không chính phương → (k, m)"""
    k = isqrt(n)
    while k > 1 and n % (k * k): k -= 1
    k = max(k, 1); return k, n // (k * k)
def rt(k, m=1):
    """k√m dạng LaTeX"""
    if m == 1 or k == 0: return N(k)
    return ('' if k == 1 else '-' if k == -1 else N(k)) + r'\sqrt{%d}' % m
def sq(n): return rt(*simp(n))
def rd(x, k=1): return round(x + 1e-12, k)
def pm(a): return ('+' if a >= 0 else '-') + N(abs(a))
PYT = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (12, 16, 20), (7, 24, 25), (10, 24, 26), (20, 21, 29), (15, 20, 25), (18, 24, 30), (12, 35, 37), (16, 30, 34), (9, 40, 41)]
CM = r'\text{ cm}'; M_ = r'\text{ m}'; DO = r'^\circ'; PC = r'\%'
