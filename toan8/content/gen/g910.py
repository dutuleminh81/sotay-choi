from core import *
from g345 import TRIPLES
G = {}
# ---------- Bài 33 ----------
def b33_side(r):
    p, q = r.sample(range(1, 7), 2); k = Fr(p, q); ab = q * r.randint(1, 4); bc = q * r.randint(1, 5)
    return dict(q=r"$\triangle DEF\backsim\triangle ABC$, $DE=%s$, $AB=%d$, $BC=%d$. Độ dài $EF$ là" % (N(k * ab), ab, bc), num=k * bc, wrong=[bc / k, k * ab, bc - ab + k * ab if bc - ab + k * ab != k * bc else k * bc + 1], e=r'Tỉ số đồng dạng $k=%s$.' % N(k))
def b33_per(r):
    k, P = r.choice([Fr(1, 2), Fr(2, 3), 2, 3, Fr(3, 2), 4]), r.randint(6, 40)
    return dict(q=r"$\triangle A'B'C'\backsim\triangle ABC$ theo tỉ số $k=%s$, chu vi $\triangle ABC$ là $%d$ cm. Chu vi $\triangle A'B'C'$ là" % (N(k), P), num=k * P, unit=r'\text{ cm}', wrong=[Fr(P) / k, k * k * P, P + k], e='Tỉ số chu vi bằng $k$.')
def b33_par(r):
    am, mb = r.randint(1, 6), r.randint(1, 6); s = am + mb; bc = s * r.randint(1, 3)
    return dict(q=r'$MN\parallel BC$ ($M\in AB$, $N\in AC$), $AM=%d$, $MB=%d$, $BC=%d$. Độ dài $MN$ là' % (am, mb, bc), num=Fr(am * bc, s), wrong=[Fr(mb * bc, s), Fr(am * bc, mb), bc - am], e=r'$\triangle AMN\backsim\triangle ABC$, $k=\dfrac{%d}{%d}$.' % (am, s))
def b33_corr(r):
    pairs = [('A', 'M'), ('B', 'N'), ('C', 'P')]; i = r.randrange(3); j = r.randrange(3)
    ok = i == j
    return dict(stmt=r'Nếu $\triangle MNP\backsim\triangle ABC$ thì $\hat %s=\hat %s$.' % (pairs[i][1], pairs[j][0]), truth=ok, e='Các đỉnh tương ứng theo đúng thứ tự viết.')
def b33_stmt(r):
    pool = [('Hai tam giác bằng nhau thì đồng dạng với tỉ số 1.', True), ('Mỗi tam giác đồng dạng với chính nó.', True),
            ('Nếu △A\'B\'C\' ∽ △ABC theo tỉ số k thì △ABC ∽ △A\'B\'C\' theo tỉ số k.', False), ('Hai tam giác đều bất kì luôn đồng dạng.', True),
            ('Hai tam giác cân bất kì luôn đồng dạng.', False), ('Hai tam giác vuông bất kì luôn đồng dạng.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Tính chất hai tam giác đồng dạng.')
G['b33'] = [b33_side, b33_per, b33_par, b33_corr, b33_stmt]

# ---------- Bài 34 ----------
def b34_ccc(r):
    a, b, c = sorted(r.sample(range(2, 10), 3))
    if a + b <= c: return None
    k = r.choice([2, 3, Fr(3, 2), Fr(5, 2)]); ok = r.random() < .5
    d, e, f = k * a, k * b, (k * c if ok else k * c + 1)
    return dict(stmt=r'Tam giác có ba cạnh $%d, %d, %d$ và tam giác có ba cạnh $%s, %s, %s$ đồng dạng.' % (a, b, c, N(d), N(e), N(f)), truth=ok, e='Trường hợp c.c.c: ba tỉ số phải bằng nhau.')
def b34_gg(r):
    a, b = r.randint(30, 90), r.randint(30, 80)
    if a + b >= 170: return None
    c = 180 - a - b
    return dict(q=r'$\triangle ABC$ có $\hat A=%d^\circ$, $\hat B=%d^\circ$; $\triangle MNP$ có $\hat M=%d^\circ$, $\hat P=%d^\circ$. Số đo $\hat N$ là' % (a, b, a, c), num=b, unit=r'^\circ', wrong=[c, a, 180 - a], e='Hai tam giác đồng dạng (g.g).')
def b34_k(r):
    ab, k, ac = r.randint(2, 9), r.randint(2, 4), r.randint(2, 12)
    return dict(q=r'$\triangle ABC\backsim\triangle DEF$, $AB=%d$, $DE=%d$, $AC=%d$. Độ dài $DF$ là' % (ab, ab * k, ac), num=ac * k, wrong=[Fr(ac, k), ac + ab * k - ab, ac * k + k], e=r'$k=%d$.' % k)
def b34_case(r):
    pool = [('hai cặp góc tương ứng bằng nhau', 'g.g'), ('ba cặp cạnh tương ứng tỉ lệ', 'c.c.c'), ('hai cặp cạnh tỉ lệ và góc xen giữa bằng nhau', 'c.g.c')]
    s, k = r.choice(pool)
    return dict(q='Hai tam giác có %s thì đồng dạng theo trường hợp' % s, a=k, wrong=[x for x in ['g.g', 'c.c.c', 'c.g.c', 'g.c.g'] if x != k], e='Ba trường hợp đồng dạng.')
def b34_cgc(r):
    ab, ac = r.randint(4, 12), r.randint(4, 12); k = r.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3)])
    ae, ad = k * ab, k * ac
    return dict(q=r'$\triangle ABC$ có $AB=%d$, $AC=%d$; $E\in AB$, $D\in AC$ với $AE=%s$, $AD=%s$. $\triangle AED\backsim\triangle ABC$ theo tỉ số' % (ab, ac, N(ae), N(ad)), num=k, wrong=[1 / k, k * k, 1 - k], e=r'$\dfrac{AE}{AB}=\dfrac{AD}{AC}=%s$, góc $A$ chung.' % N(k))
G['b34'] = [b34_ccc, b34_gg, b34_k, b34_case, b34_cgc]

# ---------- Bài 35 ----------
def b35_hyp(r):
    a, b, c = r.choice(TRIPLES); k = r.choice([1, 1, 2, 3, Fr(1, 2)])
    return dict(q=r'Tam giác vuông có hai cạnh góc vuông $%s$ và $%s$. Cạnh huyền dài' % (N(a * k), N(b * k)), num=c * k, wrong=[(a + b) * k, c * k + 1, (b - a) * k + c * k], e=r'$\sqrt{%s^2+%s^2}$.' % (N(a * k), N(b * k)))
def b35_leg(r):
    a, b, c = r.choice(TRIPLES); k = r.choice([1, 2, 3])
    return dict(q=r'Tam giác vuông có cạnh huyền $%d$, một cạnh góc vuông $%d$. Cạnh góc vuông còn lại là' % (c * k, a * k), num=b * k, wrong=[(c - a) * k, (c + a) * k, b * k + 1], e=r'$\sqrt{%d^2-%d^2}$.' % (c * k, a * k))
def b35_check(r):
    a, b, c = r.choice(TRIPLES); ok = r.random() < .5
    if not ok: c += r.choice([1, -1])
    return dict(stmt=r'Tam giác có ba cạnh $%d$, $%d$, $%d$ là tam giác vuông.' % (a, b, c), truth=ok, e=r'Kiểm tra $%d^2+%d^2$ và $%d^2$.' % (a, b, c))
def b35_ladder(r):
    a, b, c = r.choice(TRIPLES); k = r.choice([Fr(1, 2), 1, Fr(1, 10)])
    if c * k > 30: return None
    return dict(q=r'Một chiếc thang dài $%s$ m dựa vào tường, chân thang cách tường $%s$ m. Đầu thang cao' % (N(c * k), N(a * k)), num=b * k, unit=r'\text{ m}', wrong=[(c - a) * k, c * k, (b + 1) * k], e=r'$\sqrt{%s^2-%s^2}$.' % (N(c * k), N(a * k)))
def b35_tv(r):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (9, 12, 15)]); k = r.choice([4, 6, 8, 10])
    return dict(q=r'Màn hình có chiều rộng $%d$ cm, chiều cao $%d$ cm. Đường chéo màn hình là' % (b * k, a * k), num=c * k, unit=r'\text{ cm}', wrong=[(a + b) * k, c * k + 4, (b - a) * k + b * k], e=r'$\sqrt{%d^2+%d^2}$.' % (b * k, a * k))
def b35_sq(r):
    a, b = r.randint(1, 12), r.randint(1, 12)
    return dict(q=r'Tam giác vuông có hai cạnh góc vuông $%d$ và $%d$. Bình phương cạnh huyền bằng' % (a, b), num=a * a + b * b, wrong=[(a + b) ** 2, a * a * b * b, abs(a * a - b * b) if a != b else 1], e=r'$%d^2+%d^2$.' % (a, b))
G['b35'] = [b35_hyp, b35_leg, b35_check, b35_ladder, b35_tv, b35_sq]

# ---------- Bài 36 ----------
def b36_area(r):
    k, S = r.choice([2, 3, Fr(1, 2), Fr(3, 2), Fr(2, 3)]), r.randint(2, 30)
    return dict(q=r'Hai tam giác vuông đồng dạng theo tỉ số $k=%s$ (tam giác thứ nhất so với thứ hai). Diện tích tam giác thứ hai là $%d$. Diện tích tam giác thứ nhất là' % (N(k), S), num=k * k * S, wrong=[k * S, S / (k * k), 2 * k * S], e='Tỉ số diện tích bằng $k^2$.')
def b36_h(r):
    p, q = r.randint(1, 6), r.randint(1, 6)
    bh, ch = p * p, q * q
    return dict(q=r'$\triangle ABC$ vuông tại $A$, đường cao $AH$, $BH=%d$, $CH=%d$. Độ dài $AH$ là' % (bh, ch), num=p * q, wrong=[Fr(bh + ch, 2), bh * ch, p + q], e=r'$AH^2=BH\cdot CH=%d$.' % (bh * ch))
def b36_ab(r):
    m, n = r.randint(1, 6), r.randint(1, 6); bh = m * m; bc = n * n
    if bc <= bh or (bh * bc) ** .5 != int((bh * bc) ** .5): return None
    return dict(q=r'$\triangle ABC$ vuông tại $A$, đường cao $AH$, $BH=%d$, $BC=%d$. Độ dài $AB$ là' % (bh, bc), num=m * n, wrong=[bc - bh, Fr(bh + bc, 2), m * n + 1], e=r'$AB^2=BH\cdot BC$.')
def b36_ah(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'$\triangle ABC$ vuông tại $A$, $AB=%d$, $AC=%d$. Đường cao $AH$ dài' % (a, b), num=Fr(a * b, c), wrong=[Fr(a * b, 2), Fr(c, 2), Fr(a + b, 2)], e=r'$AH=\dfrac{AB\cdot AC}{BC}=\dfrac{%d}{%d}$.' % (a * b, c))
def b36_stmt(r):
    pool = [('Hai tam giác vuông có một góc nhọn bằng nhau thì đồng dạng.', True), ('Hai tam giác vuông cân bất kì đồng dạng.', True),
            ('Tỉ số diện tích của hai tam giác đồng dạng bằng tỉ số đồng dạng.', False), ('Tỉ số hai đường cao tương ứng của hai tam giác đồng dạng bằng tỉ số đồng dạng.', True),
            ('Hai tam giác vuông có cạnh huyền và một cạnh góc vuông tỉ lệ thì đồng dạng.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Các trường hợp đồng dạng của tam giác vuông.')
G['b36'] = [b36_area, b36_h, b36_ab, b36_ah, b36_stmt]

# ---------- Bài 37 ----------
def b37_vt(r):
    k, d = r.choice([2, 3, Fr(1, 2), Fr(3, 2), Fr(5, 2)]), r.randint(1, 12)
    return dict(q=r"Phép vị tự tâm $O$ tỉ số $k=%s$ biến $M$ thành $M'$, $OM=%d$. Độ dài $OM'$ là" % (N(k), d), num=k * d, wrong=[d / k, k * d + d, d + k], e=r"$OM'=k\cdot OM$.")
def b37_map(r):
    s = r.choice([10000, 20000, 25000, 50000, 100000, 200000]); d = r.choice([1, 2, 3, 4, 5, 6, 8, 10, 12])
    return dict(q=r'Bản đồ tỉ lệ $1:%s$. Đoạn $%d$ cm trên bản đồ ứng với độ dài thực tế là' % (format(s, ',').replace(',', '\\,'), d), num=Fr(s * d, 100000), unit=r'\text{ km}', wrong=[Fr(s * d, 10000), Fr(s * d, 1000000), Fr(s * d, 100000) + 1], e=r'$%d\cdot%d$ cm.' % (d, s))
def b37_photo(r):
    w, h, k = r.randint(2, 9), r.randint(3, 12), r.choice([2, 3, Fr(3, 2), Fr(5, 2)])
    if w == h: return None
    return dict(q=r'Ảnh $%d\times%d$ cm được phóng to đồng dạng, chiều thứ nhất thành $%s$ cm. Chiều thứ hai mới là' % (w, h, N(w * k)), num=h * k, unit=r'\text{ cm}', wrong=[h + w * k - w, h * k * k, h * w], e=r'Tỉ số $k=%s$.' % N(k))
def b37_kind(r):
    pool = [('hai hình vuông', True), ('hai đường tròn', True), ('hai tam giác đều', True), ('hai hình chữ nhật', False), ('hai hình thoi', False), ('hai tam giác cân', False), ('hai hình bình hành', False)]
    s, t = r.choice(pool); return dict(stmt='Hai hình bất kì trong nhóm "%s" luôn đồng dạng.' % s, truth=t, e='Chỉ những hình có cùng hình dạng (chỉ khác kích thước) mới luôn đồng dạng.')
G['b37'] = [b37_vt, b37_map, b37_photo, b37_kind]

# ---------- Bài 38–39 ----------
def b38_sxq(r):
    a, d = r.randint(2, 12), r.randint(2, 15)
    return dict(q=r'Hình chóp tam giác đều có cạnh đáy $%d$ cm, trung đoạn $%d$ cm. Diện tích xung quanh là' % (a, d), num=Fr(3 * a * d, 2), unit=r'\text{ cm}^2', wrong=[3 * a * d, a * d, Fr(a * d, 2)], e=r'$p=%s$, $S_{xq}=p\cdot d$.' % N(Fr(3 * a, 2)))
def b38_v(r):
    S, h = r.randint(3, 30), r.randint(2, 15)
    return dict(q=r'Hình chóp tam giác đều có diện tích đáy $%d$ cm², chiều cao $%d$ cm. Thể tích là' % (S, h), num=Fr(S * h, 3), unit=r'\text{ cm}^3', wrong=[S * h, Fr(S * h, 2), Fr(S * h, 6)], e=r'$V=\dfrac13S h$.')
def b38_d(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Hình chóp tam giác đều có cạnh đáy $%d$, cạnh bên $%d$. Trung đoạn dài' % (2 * a, c), num=b, wrong=[c - a, c, b + 1], e=r'$\sqrt{%d^2-%d^2}$.' % (c, a))
def b38_cnt(r):
    t = r.choice([('mặt', 4), ('cạnh', 6), ('đỉnh', 4), ('mặt bên', 3), ('cạnh bên', 3)])
    return dict(q='Hình chóp tam giác đều có bao nhiêu %s?' % t[0], num=t[1], wrong=[t[1] + 1, t[1] - 1, t[1] + 2], e='Đáy tam giác và 3 mặt bên.')
def b38_stmt(r):
    pool = [('Mặt bên của hình chóp tam giác đều là các tam giác cân bằng nhau.', True), ('Đáy hình chóp tam giác đều là tam giác vuông.', False),
            ('Chân đường cao hình chóp tam giác đều là trọng tâm tam giác đáy.', True), ('Diện tích xung quanh bằng nửa chu vi đáy nhân cạnh bên.', False),
            ('Thể tích hình chóp bằng một phần ba tích diện tích đáy và chiều cao.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Tính chất hình chóp tam giác đều.')
G['b38'] = [b38_sxq, b38_v, b38_d, b38_cnt, b38_stmt]

def b39_v(r):
    a, h = r.randint(2, 12), r.randint(2, 15)
    return dict(q=r'Hình chóp tứ giác đều có cạnh đáy $%d$ cm, chiều cao $%d$ cm. Thể tích là' % (a, h), num=Fr(a * a * h, 3), unit=r'\text{ cm}^3', wrong=[a * a * h, Fr(a * h, 3), Fr(a * a * h, 2)], e=r'$V=\dfrac13a^2h$.')
def b39_sxq(r):
    a, d = r.randint(2, 15), r.randint(2, 15)
    return dict(q=r'Hình chóp tứ giác đều có cạnh đáy $%d$ cm, trung đoạn $%d$ cm. Diện tích xung quanh là' % (a, d), num=2 * a * d, unit=r'\text{ cm}^2', wrong=[4 * a * d, a * d, 2 * a * d + a * a], e=r'$p=%d$.' % (2 * a))
def b39_d(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Hình chóp tứ giác đều có cạnh đáy $%d$, chiều cao $%d$. Trung đoạn dài' % (2 * a, b), num=c, wrong=[a + b, c + 1, 2 * a], e=r'$d=\sqrt{h^2+(a/2)^2}$.')
def b39_stp(r):
    a, d = r.randint(2, 12), r.randint(2, 12)
    return dict(q=r'Hình chóp tứ giác đều cạnh đáy $%d$ cm, trung đoạn $%d$ cm. Diện tích toàn phần là' % (a, d), num=2 * a * d + a * a, unit=r'\text{ cm}^2', wrong=[2 * a * d, 4 * a * d + a * a, a * d + a * a], e=r'$S_{xq}+S_{đáy}$.')
def b39_h(r):
    a, h = r.randint(2, 9), r.randint(2, 12)
    return dict(q=r'Hình chóp tứ giác đều có thể tích $%s$ cm³, cạnh đáy $%d$ cm. Chiều cao là' % (N(Fr(a * a * h, 3)), a), num=h, unit=r'\text{ cm}', wrong=[Fr(a * a * h, 3 * a), h * 3, Fr(h, 3)], e=r'$h=\dfrac{3V}{a^2}$.')
def b39_cnt(r):
    t = r.choice([('mặt', 5), ('cạnh', 8), ('đỉnh', 5), ('mặt bên', 4), ('cạnh bên', 4)])
    return dict(q='Hình chóp tứ giác đều có bao nhiêu %s?' % t[0], num=t[1], wrong=[t[1] + 1, t[1] - 1, t[1] + 2], e='Đáy hình vuông và 4 mặt bên.')
def b39_stmt(r):
    pool = [('Đáy của hình chóp tứ giác đều là hình vuông.', True), ('Đáy của hình chóp tứ giác đều là hình chữ nhật bất kì.', False),
            ('Chân đường cao của hình chóp tứ giác đều là giao điểm hai đường chéo của đáy.', True), ('Diện tích xung quanh bằng chu vi đáy nhân trung đoạn.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Tính chất hình chóp tứ giác đều.')
G['b39'] = [b39_v, b39_sxq, b39_d, b39_stp, b39_h, b39_cnt, b39_stmt]
