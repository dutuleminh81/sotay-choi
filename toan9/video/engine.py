"""Dựng video lý thuyết Toán 9 bằng Manim (chữ Pango, không cần LaTeX).
Chạy: LESSON=b1 manim -ql engine.py Lesson"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(__file__))
from manim import *
from scripts import SCRIPTS
from speech import speak, tts
VOICE_ON = os.environ.get('T8_VOICE_OFF') != '1'

FONT = 'DejaVu Sans'
config.background_color = '#0f1626'
BLUE_, ORANGE_, GREEN_, PURPLE_, YEL = '#4f8cff', '#ff9f43', '#2ecc71', '#e056fd', '#f6d55c'

def T(s, size=30, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)

def para(lines, size=28, color=WHITE, width=12.5):
    g = VGroup(*[T(l, size, color) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=.22)
    if g.width > width: g.scale_to_fit_width(width)
    return g

ANIM_INTRO = {
 'blocks': 'Các em quan sát mô hình: mỗi khối biểu diễn một đơn thức.',
 'tiles': 'Mỗi tấm ghép biểu diễn một hạng tử. Các em xem cách thu gọn đa thức.',
 'rect4': 'Diện tích hình chữ nhật lớn bằng tổng diện tích bốn hình nhỏ.',
 'square_sum': 'Hình vuông cạnh a cộng bê được chia thành bốn phần.',
 'diff_sq': 'Từ hình vuông cạnh a, ta cắt đi một hình vuông nhỏ cạnh bê.',
 'cube': 'Khối lập phương cạnh a cộng bê được tách thành tám khối nhỏ.',
 'cube:True': 'Từ khối lập phương lớn, ta bỏ đi một khối lập phương nhỏ.',
 'factor': 'Ta ghép các tấm thành một hình chữ nhật để phân tích đa thức thành nhân tử.',
 'quad': 'Các em quan sát tứ giác A Bê Xê Đê và đường chéo A Xê.',
 'trapezoid': 'Các em quan sát hình thang cân và các yếu tố bằng nhau của nó.',
 'para': 'Các em quan sát hình và các tính chất về cạnh, góc, đường chéo.',
 'thales:thales': 'Các em quan sát tam giác có một đường thẳng song song với một cạnh.',
 'thales:mid': 'Các em quan sát đường trung bình của tam giác.',
 'thales:bis': 'Các em quan sát đường phân giác trong tam giác.',
 'bars': 'Các em quan sát biểu đồ biểu diễn dữ liệu.',
 'bars:True': 'Các em quan sát biểu đồ hình quạt tròn.',
 'line': 'Các em quan sát đồ thị hàm số bậc nhất trên mặt phẳng tọa độ.',
 'line:True': 'Các em quan sát các đường thẳng có cùng hệ số góc.',
 'fraction': 'Các em quan sát đồ thị để thấy khi nào phân thức không xác định.',
 'balance': 'Cùng giải phương trình từng bước, giống như giữ thăng bằng một chiếc cân.',
 'dice': 'Cùng làm thí nghiệm gieo một con xúc xắc.',
 'freq': 'Cùng tung đồng xu nhiều lần và ghi lại kết quả.',
 'similar': 'Các em quan sát hai tam giác đồng dạng.',
 'pyth': 'Các em quan sát tam giác vuông và ba cạnh của nó.',
 'homothety': 'Các em quan sát cách phóng to một hình từ một điểm cố định.',
 'pyramid': 'Các em quan sát hình chóp đều và các yếu tố của nó.',
}

class Lesson(Scene):
    def construct(self):
        lid = os.environ.get('LESSON', 'b1')
        S = SCRIPTS[lid]
        self.header = None; self.audio_end = 0
        for st in S:
            getattr(self, 'st_' + st[0])(*st[1:])
        self.flush(); self.say('Chúc các em học tốt!', raw=True); self.flush(); self.wait(1)

    # ---------- giọng đọc ----------
    def flush(self, pad=0):
        rem = self.audio_end - self.renderer.time
        if rem > 0: self.wait(rem + pad)
    def say(self, text, raw=False):
        self.flush()
        if not VOICE_ON: return
        t = text if raw else speak(text)
        if not t.strip(): return
        if os.environ.get('T8_COLLECT'):
            with open(os.environ['T8_COLLECT'], 'a', encoding='utf-8') as f: f.write(t.replace('\n', ' ') + '\n')
            self.audio_end = self.renderer.time + .1; return
        path, d = tts(t)
        self.add_sound(path)
        self.audio_end = self.renderer.time + d + .35

    # ---------- khung ----------
    def clear_body(self):
        keep = [self.header] if self.header else []
        rest = [m for m in self.mobjects if m not in keep]
        if rest: self.play(*[FadeOut(m) for m in rest], run_time=.5)

    def st_title(self, title, sub=''):
        t = T(title, 44, YEL); s = T(sub or 'Toán 9 – Kết nối tri thức', 26, GRAY_B)
        g = VGroup(t, s).arrange(DOWN, buff=.4)
        if t.width > 12.5: t.scale_to_fit_width(12.5)
        self.say('Chào các em! Hôm nay chúng ta cùng học ' + speak(title), raw=True)
        self.play(Write(t), run_time=2); self.play(FadeIn(s)); self.flush(); self.wait(.5)
        self.play(FadeOut(s), t.animate.scale(.55).to_edge(UP, buff=.25))
        self.header = t

    def st_text(self, head, lines, wait=None):
        self.clear_body()
        h = T(head, 34, BLUE_).next_to(self.header, DOWN, buff=.45).to_edge(LEFT, buff=.7)
        body = para(lines).next_to(h, DOWN, buff=.35, aligned_edge=LEFT)
        self.say(head)
        self.play(FadeIn(h, shift=RIGHT*.3))
        for l, src in zip(body, lines):
            self.say(src)
            self.play(FadeIn(l, shift=UP*.15), run_time=.9)
        self.flush(); self.wait(1.2)

    def st_formula(self, head, lines):
        self.clear_body()
        h = T(head, 34, BLUE_).next_to(self.header, DOWN, buff=.45)
        fs = VGroup(*[T(l, 38, WHITE) for l in lines]).arrange(DOWN, buff=.45).next_to(h, DOWN, buff=.5)
        if fs.width > 12.5: fs.scale_to_fit_width(12.5)
        box = SurroundingRectangle(fs, color=YEL, buff=.3, corner_radius=.15)
        self.say(head)
        self.play(FadeIn(h))
        for f, src in zip(fs, lines): self.say(src); self.play(Write(f), run_time=1.5)
        self.flush(); self.play(Create(box)); self.wait(1.5)

    def st_example(self, q, steps):
        self.clear_body()
        h = T('Ví dụ', 34, ORANGE_).next_to(self.header, DOWN, buff=.45).to_edge(LEFT, buff=.7)
        qq = para([q], 28).next_to(h, DOWN, buff=.3, aligned_edge=LEFT)
        self.say('Ví dụ. ' + speak(q), raw=True)
        self.play(FadeIn(h), FadeIn(qq)); self.flush(); self.wait(1.2)
        ss = para(steps, 28, GREEN_).next_to(qq, DOWN, buff=.4, aligned_edge=LEFT)
        for s, src in zip(ss, steps): self.say(src); self.play(Write(s), run_time=1.3)
        self.flush(); self.wait(1.5)

    def st_summary(self, lines):
        self.clear_body()
        h = T('Ghi nhớ', 36, YEL).next_to(self.header, DOWN, buff=.45)
        body = VGroup(*[T('• ' + l, 28) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=.3).next_to(h, DOWN, buff=.4)
        if body.width > 12.5: body.scale_to_fit_width(12.5)
        self.say('Ghi nhớ.', raw=True)
        self.play(FadeIn(h))
        for b, src in zip(body, lines): self.say(src); self.play(FadeIn(b, shift=RIGHT*.2), run_time=.8)
        self.flush(); self.wait(2)

    def st_anim(self, key, *a):
        self.clear_body()
        intro = ANIM_INTRO.get(key + ':' + ':'.join(map(str, a))) or ANIM_INTRO.get(key)
        if intro: self.say(intro, raw=True)
        getattr(self, 'an_' + key)(*a)
        self.flush(); self.wait(1.5)

    # ---------- hình động ----------
    def cap(self, s, color=WHITE):
        self.say(s)
        c = T(s, 30, color).to_edge(DOWN, buff=.5)
        if c.width > 13: c.scale_to_fit_width(13)
        return c

    def an_blocks(self, coef=3):
        boxes = VGroup(*[Rectangle(width=1.2, height=1.2, fill_color=BLUE_, fill_opacity=.8, stroke_color=WHITE) for _ in range(coef)]).arrange(RIGHT, buff=.4)
        labs = VGroup(*[T('x²y', 26).move_to(b) for b in boxes])
        self.play(LaggedStart(*[GrowFromCenter(b) for b in boxes], lag_ratio=.3), FadeIn(labs))
        c = self.cap(f'{coef} khối giống nhau: {coef}x²y — hệ số {coef}, phần biến x²y, bậc 2 + 1 = 3', YEL)
        self.play(Write(c)); self.wait(2)
        two = VGroup(*[Rectangle(width=1.2, height=1.2, fill_color=GREEN_, fill_opacity=.8, stroke_color=WHITE) for _ in range(2)]).arrange(RIGHT, buff=.4).next_to(boxes, DOWN, buff=.6)
        self.play(FadeIn(two), FadeIn(VGroup(*[T('x²y', 26).move_to(b) for b in two])))
        c2 = self.cap(f'Đồng dạng: {coef}x²y + 2x²y = {coef+2}x²y', GREEN_)
        self.play(Transform(c, c2)); self.wait(2)

    def an_tiles(self):
        def tile(w, h, col, lab):
            r = Rectangle(width=w, height=h, fill_color=col, fill_opacity=.85, stroke_color=WHITE)
            return VGroup(r, T(lab, 22).move_to(r))
        row = VGroup(tile(1.5, 1.5, BLUE_, 'x²'), tile(1.5, 1.5, BLUE_, 'x²'), tile(.5, 1.5, ORANGE_, 'x'), tile(.5, 1.5, ORANGE_, 'x'), tile(.5, 1.5, ORANGE_, 'x'),
                    tile(.5, 1.5, RED, '−x'), tile(.5, .5, GREEN_, '1')).arrange(RIGHT, buff=.25)
        self.play(LaggedStart(*[FadeIn(t, shift=UP*.3) for t in row], lag_ratio=.15))
        c = self.cap('2x² + 3x − x + 1', WHITE); self.play(Write(c)); self.wait(1)
        self.play(row[4].animate.shift(UP*2), row[5].animate.shift(UP*2)); self.play(FadeOut(row[4]), FadeOut(row[5]))
        self.play(Transform(c, self.cap('Thu gọn: 2x² + 2x + 1 (bậc 2)', YEL))); self.wait(2)

    def an_rect4(self, A='x', B='a', C='x', D='b', cap='(x + a)(x + b) = x² + ax + bx + ab'):
        o = LEFT*2.5 + DOWN*1.5; x, a, b = 2.6, 1.2, .9
        R = lambda w, h, p, col, lab: VGroup(Rectangle(width=w, height=h, fill_color=col, fill_opacity=.8, stroke_color=WHITE).move_to(p + RIGHT*w/2 + UP*h/2), T(lab, 26).move_to(p + RIGHT*w/2 + UP*h/2))
        parts = [R(x, x, o, BLUE_, C+'·'+A if C!=A else A+'²'), R(a, x, o+RIGHT*x, ORANGE_, B+C), R(x, b, o+UP*x, GREEN_, D+A), R(a, b, o+RIGHT*x+UP*x, PURPLE_, B+D)]
        self.play(LaggedStart(*[FadeIn(p) for p in parts], lag_ratio=.4), run_time=2.5)
        br1 = Brace(VGroup(parts[0], parts[1]), DOWN); br2 = Brace(VGroup(parts[0], parts[2]), LEFT)
        self.play(FadeIn(br1), FadeIn(T(f'{A} + {B}', 26).next_to(br1, DOWN, buff=.15)), FadeIn(br2), FadeIn(T(f'{C} + {D}', 26).next_to(br2, LEFT, buff=.15)))
        self.play(*[p.animate.shift((p.get_center() - (o + RIGHT*1.9+UP*1.9))*.18) for p in parts])
        c = self.cap(cap, YEL); self.play(Write(c)); self.wait(2.5)

    def an_square_sum(self):
        self.an_rect4('a', 'b', 'a', 'b', '(a + b)² = a² + 2ab + b²')

    def an_diff_sq(self):
        a, b = 3.2, 1.2; o = LEFT*3 + DOWN*1.8
        big = Rectangle(width=a, height=a, fill_color=BLUE_, fill_opacity=.8, stroke_color=WHITE).move_to(o + RIGHT*a/2 + UP*a/2)
        cut = Rectangle(width=b, height=b, fill_color=RED, fill_opacity=.8, stroke_color=WHITE).move_to(o + RIGHT*(a-b/2) + UP*(a-b/2))
        self.play(FadeIn(big), FadeIn(T('a²', 30).move_to(big).shift(LEFT*.4+DOWN*.4))); self.play(FadeIn(cut))
        self.play(Write(self.cap('Cắt bỏ hình vuông b² ở góc', RED))); self.play(FadeOut(cut)); self.wait(.5)
        self.clear_body()
        p1 = Rectangle(width=a-b, height=a, fill_color=BLUE_, fill_opacity=.8, stroke_color=WHITE).move_to(o + RIGHT*(a-b)/2 + UP*a/2)
        p2 = Rectangle(width=b, height=a-b, fill_color=ORANGE_, fill_opacity=.8, stroke_color=WHITE).move_to(o + RIGHT*(a-b/2) + UP*(a-b)/2)
        self.play(FadeIn(p1), FadeIn(p2)); self.wait(.5)
        self.play(Rotate(p2, PI/2), run_time=1)
        self.play(p2.animate.next_to(p1, UP, buff=0).align_to(p1, LEFT), run_time=1.5)
        g = VGroup(p1, p2)
        br1 = Brace(g, RIGHT); br2 = Brace(g, DOWN)
        self.play(FadeIn(br1), FadeIn(T('a + b', 26).next_to(br1, RIGHT, buff=.15)), FadeIn(br2), FadeIn(T('a − b', 26).next_to(br2, DOWN, buff=.15)))
        self.play(Write(self.cap('a² − b² = (a − b)(a + b)', YEL))); self.wait(2.5)

    def an_cube(self, minus=False):
        # khối lập phương vẽ phối cảnh đơn giản
        def cube(p, s, col):
            f = Square(s, fill_color=col, fill_opacity=.85, stroke_color=WHITE).move_to(p)
            top = Polygon(f.get_corner(UL), f.get_corner(UR), f.get_corner(UR)+np.array([s*.45, s*.35, 0]), f.get_corner(UL)+np.array([s*.45, s*.35, 0]), fill_color=col, fill_opacity=.6, stroke_color=WHITE)
            side = Polygon(f.get_corner(UR), f.get_corner(DR), f.get_corner(DR)+np.array([s*.45, s*.35, 0]), f.get_corner(UR)+np.array([s*.45, s*.35, 0]), fill_color=col, fill_opacity=.45, stroke_color=WHITE)
            return VGroup(f, top, side)
        if not minus:
            items = [('a³', BLUE_, 1), ('a²b', ORANGE_, 3), ('ab²', GREEN_, 3), ('b³', PURPLE_, 1)]
            grp = VGroup()
            for lab, col, n in items:
                g = VGroup(*[cube(ORIGIN, .9, col) for _ in range(n)]).arrange(RIGHT, buff=.35)
                g.add(T(lab + ('' if n == 1 else f'  ×{n}'), 26).next_to(g, DOWN, buff=.2)); grp.add(g)
            grp.arrange(RIGHT, buff=.7).scale_to_fit_width(12.5)
            self.play(LaggedStart(*[FadeIn(g, shift=UP*.3) for g in grp], lag_ratio=.5), run_time=3)
            self.play(Write(self.cap('(a + b)³ = a³ + 3a²b + 3ab² + b³', YEL))); self.wait(2.5)
        else:
            big = cube(LEFT*2, 2.6, BLUE_); small = cube(LEFT*2+UR*.0+np.array([.8, .8, 0]), 1, RED)
            self.play(FadeIn(big)); self.play(FadeIn(small)); self.play(FadeOut(small))
            t = para(['a³ − b³ = (a − b)a² + (a − b)ab + (a − b)b²', '          = (a − b)(a² + ab + b²)'], 30, YEL).to_edge(DOWN, buff=.5)
            self.say('a lập phương trừ bê lập phương bằng a trừ bê, nhân a bình phương cộng a bê cộng bê bình phương', raw=True)
            self.play(Write(t)); self.wait(1)

    def an_factor(self):
        self.an_rect4('x', '2', 'x', '3', 'x² + 5x + 6 = (x + 2)(x + 3)')

    def tri(self, A, B, C, names='ABC', col=BLUE_):
        p = Polygon(A, B, C, fill_color=col, fill_opacity=.35, stroke_color=WHITE)
        labs = VGroup(*[T(n, 28).next_to(pt, d, buff=.15) for n, pt, d in zip(names, [A, B, C], [UP, DL, DR])])
        return VGroup(p, labs)

    def an_quad(self):
        A, B, C, D = [np.array(p) for p in [(-3, -1.5, 0), (2.5, -2, 0), (3, 1.5, 0), (-2, 1.8, 0)]]
        q = Polygon(A, B, C, D, fill_color=BLUE_, fill_opacity=.35, stroke_color=WHITE)
        labs = VGroup(*[T(n, 28).next_to(p, d, buff=.15) for n, p, d in zip('ABCD', [A, B, C, D], [DL, DR, UR, UL])])
        self.play(Create(q), FadeIn(labs))
        d = DashedLine(A, C, color=YEL); self.play(Create(d))
        t1 = Polygon(A, B, C, fill_color=ORANGE_, fill_opacity=.5, stroke_width=0); t2 = Polygon(A, C, D, fill_color=GREEN_, fill_opacity=.5, stroke_width=0)
        self.play(FadeIn(t1)); self.play(FadeIn(t2))
        self.play(Write(self.cap('Đường chéo AC chia tứ giác thành 2 tam giác: tổng các góc = 2 · 180° = 360°', YEL))); self.wait(2.5)

    def an_trapezoid(self):
        A, B, C, D = [np.array(p) for p in [(-1.5, 1.2, 0), (1.5, 1.2, 0), (3, -1.5, 0), (-3, -1.5, 0)]]
        q = Polygon(A, B, C, D, fill_color=ORANGE_, fill_opacity=.35, stroke_color=WHITE)
        labs = VGroup(*[T(n, 28).next_to(p, d, buff=.15) for n, p, d in zip('ABCD', [A, B, C, D], [UL, UR, DR, DL])])
        self.play(Create(q), FadeIn(labs))
        self.play(Create(DashedLine(A, C, color=YEL)), Create(DashedLine(B, D, color=GREEN_)))
        self.play(Write(self.cap('Hình thang cân: AD = BC, AC = BD, góc C = góc D', YEL))); self.wait(2.5)

    def an_para(self, kind='hbh'):
        if kind == 'hbh': A, B, C, D = (-3, -1.3, 0), (1.5, -1.3, 0), (3, 1.3, 0), (-1.5, 1.3, 0); msg = 'Hai đường chéo cắt nhau tại trung điểm O của mỗi đường'
        elif kind == 'hcn': A, B, C, D = (-2.8, -1.4, 0), (2.8, -1.4, 0), (2.8, 1.4, 0), (-2.8, 1.4, 0); msg = 'Hình chữ nhật: hai đường chéo bằng nhau, OA = OB = OC = OD'
        else: A, B, C, D = (-3, 0, 0), (0, -1.6, 0), (3, 0, 0), (0, 1.6, 0); msg = 'Hình thoi: hai đường chéo vuông góc, là phân giác các góc'
        A, B, C, D = map(np.array, (A, B, C, D))
        q = Polygon(A, B, C, D, fill_color=GREEN_, fill_opacity=.3, stroke_color=WHITE)
        labs = VGroup(*[T(n, 28).next_to(p, d, buff=.15) for n, p, d in zip('ABCD', [A, B, C, D], [DL, DR, UR, UL])])
        self.play(Create(q), FadeIn(labs))
        O = (A + C) / 2
        self.play(Create(Line(A, C, color=YEL)), Create(Line(B, D, color=ORANGE_)))
        self.play(FadeIn(Dot(O, color=RED)), FadeIn(T('O', 24).next_to(O, RIGHT, buff=.15)))
        if kind == 'hthoi': self.play(Create(RightAngle(Line(O, C), Line(O, D), length=.3, color=RED)))
        self.play(Write(self.cap(msg, YEL))); self.wait(2.5)

    def an_thales(self, mode='thales'):
        A, B, C = np.array((0, 2.3, 0)), np.array((-3.5, -2, 0)), np.array((3, -2, 0))
        t = self.tri(A, B, C); self.play(Create(t[0]), FadeIn(t[1]))
        if mode == 'thales':
            k = ValueTracker(.4)
            DE = always_redraw(lambda: Line(A + (B-A)*k.get_value(), A + (C-A)*k.get_value(), color=ORANGE_, stroke_width=6))
            self.play(Create(DE)); self.play(Write(self.cap('DE ∥ BC  ⇒  AD/AB = AE/AC = DE/BC', YEL)))
            self.play(k.animate.set_value(.8), run_time=2); self.play(k.animate.set_value(.3), run_time=2)
        elif mode == 'mid':
            M, N = (A+B)/2, (A+C)/2
            self.play(FadeIn(Dot(M)), FadeIn(Dot(N)), FadeIn(T('M', 26).next_to(M, LEFT)), FadeIn(T('N', 26).next_to(N, RIGHT)))
            self.play(Create(Line(M, N, color=ORANGE_, stroke_width=6)))
            self.play(Write(self.cap('MN ∥ BC và MN = BC/2', YEL)))
        else:
            ab, ac = np.linalg.norm(A-B), np.linalg.norm(A-C); D = B + (C-B)*ab/(ab+ac)
            self.play(Create(Line(A, D, color=ORANGE_, stroke_width=6)), FadeIn(T('D', 26).next_to(D, DOWN)))
            self.play(Write(self.cap('AD phân giác  ⇒  DB/DC = AB/AC', YEL)))
        self.wait(2)

    def an_bars(self, pie=False):
        vals, names, cols = [12, 8, 6, 14], ['Toán', 'Văn', 'Anh', 'KHTN'], [BLUE_, ORANGE_, GREEN_, PURPLE_]
        if not pie:
            ch = BarChart(vals, bar_names=None, y_range=[0, 16, 4], bar_colors=cols, y_length=4.5, x_length=8, y_axis_config={'include_numbers': False})
            self.play(Create(ch), run_time=2.5)
            self.play(*[FadeIn(T(n_, 22).next_to(bar, DOWN, buff=.15)) for n_, bar in zip(names, ch.bars)])
            self.play(Write(self.cap('Biểu đồ cột: so sánh số lượng giữa các nhóm', YEL)))
        else:
            S = sum(vals); a0 = 0; secs = VGroup()
            for v_, c_, n_ in zip(vals, cols, names):
                a = v_/S*TAU; s = AnnularSector(inner_radius=0, outer_radius=2.2, angle=a, start_angle=a0, color=c_, fill_opacity=.85)
                lab = T(f'{n_} {round(v_/S*100)}%', 22).move_to(2.9*np.array([math.cos(a0+a/2), math.sin(a0+a/2), 0]))
                secs.add(VGroup(s, lab)); a0 += a
            self.play(LaggedStart(*[FadeIn(s) for s in secs], lag_ratio=.4), run_time=2.5)
            self.play(Write(self.cap('Góc ở tâm = p% · 360°', YEL)))
        self.wait(2)

    def axes(self):
        ax = Axes(x_range=[-5, 5, 1], y_range=[-4, 4, 1], x_length=8, y_length=5.4, axis_config={'include_numbers': False}).shift(DOWN*.4)
        nums = VGroup(*[T(str(i), 18, GRAY_B).next_to(ax.c2p(i, 0), DOWN, buff=.12) for i in range(-5, 6) if i], *[T(str(j), 18, GRAY_B).next_to(ax.c2p(0, j), LEFT, buff=.12) for j in range(-4, 5) if j])
        ax.add(nums)
        return ax

    def an_line(self, slope=False):
        ax = self.axes(); self.play(Create(ax))
        def xr(a, b):
            if abs(a) < 1e-9: return [-5, 5]
            x1, x2 = sorted([(4 - b)/a, (-4 - b)/a]); return [max(-5, x1), min(5, x2)]
        if not slope:
            a, b = ValueTracker(2), ValueTracker(-1)
            g = always_redraw(lambda: ax.plot(lambda x: a.get_value()*x + b.get_value(), x_range=xr(a.get_value(), b.get_value()), color=BLUE_).set_stroke(width=5))
            self.play(Create(g)); self.play(Write(self.cap('y = ax + b: đường thẳng cắt Oy tại (0; b)', YEL)))
            self.play(b.animate.set_value(2), run_time=2); self.play(a.animate.set_value(.5), run_time=2); self.play(a.animate.set_value(-1), run_time=2)
        else:
            l1 = ax.plot(lambda x: x + 1, x_range=xr(1, 1), color=BLUE_); l2 = ax.plot(lambda x: x - 2, x_range=xr(1, -2), color=ORANGE_)
            self.play(Create(l1), Create(l2)); self.play(Write(self.cap('Cùng hệ số góc a, khác b ⇒ hai đường thẳng song song', YEL)))
        self.wait(1.5)

    def an_fraction(self):
        ax = self.axes(); self.play(Create(ax))
        g1 = ax.plot(lambda x: x + 1, x_range=[-5, .95], color=ORANGE_); g2 = ax.plot(lambda x: x + 1, x_range=[1.05, 3], color=ORANGE_)
        hole = Circle(.09, color=RED).move_to(ax.c2p(1, 2))
        self.play(Create(g1), Create(g2)); self.play(Create(hole))
        self.play(Write(self.cap('(x² − 1)/(x − 1) = x + 1 với x ≠ 1: tại x = 1 phân thức không xác định', YEL))); self.wait(2)

    def an_balance(self):
        steps = ['3x + 2 = x + 8', '3x − x = 8 − 2   (chuyển vế, đổi dấu)', '2x = 6', 'x = 3   (chia hai vế cho 2)']
        ms = VGroup(*[T(s, 36) for s in steps]).arrange(DOWN, buff=.45, aligned_edge=LEFT)
        for m, src in zip(ms, steps): self.say(src); self.play(Write(m), run_time=1)
        self.play(Circumscribe(ms[-1], color=YEL)); self.wait(1.5)

    def an_dice(self, kind='outcomes'):
        faces = VGroup()
        for n in range(1, 7):
            sq = RoundedRectangle(width=1.1, height=1.1, corner_radius=.15, fill_color=WHITE, fill_opacity=1, stroke_color=GRAY)
            pts = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
            faces.add(VGroup(sq, *[Dot(sq.get_center() + np.array([x*.3, y*.3, 0]), radius=.08, color=BLACK) for x, y in pts]))
        faces.arrange(RIGHT, buff=.35).shift(UP*.5)
        self.play(LaggedStart(*[FadeIn(f, shift=UP*.3) for f in faces], lag_ratio=.2))
        self.last_cap = self.cap('Gieo xúc xắc: 6 kết quả có thể, đồng khả năng'); self.play(Write(self.last_cap))
        self.wait(1)
        self.play(*[faces[i][0].animate.set_fill(ORANGE_) for i in (1, 3, 5)])
        c = self.cap('Biến cố "số chấm chẵn": 3 kết quả thuận lợi ⇒ P = 3/6 = 1/2', YEL)
        self.play(FadeOut(self.last_cap)); self.play(Write(c)); self.wait(2)

    def an_freq(self):
        ax = Axes(x_range=[0, 500, 100], y_range=[0, 1, .25], x_length=9, y_length=4.5, axis_config={'include_numbers': False}).shift(DOWN*.3)
        ax.add(*[T(str(i), 18, GRAY_B).next_to(ax.c2p(i, 0), DOWN, buff=.12) for i in range(100, 501, 100)], *[T(t_, 18, GRAY_B).next_to(ax.c2p(0, y_), LEFT, buff=.12) for t_, y_ in [('0,5', .5), ('1', 1)]])
        self.play(Create(ax)); self.play(Create(DashedLine(ax.c2p(0, .5), ax.c2p(500, .5), color=YEL)))
        random.seed(3); h = 0; pts = []
        for i in range(1, 501):
            h += random.random() < .5; pts.append(ax.c2p(i, h/i))
        path = VMobject(color=ORANGE_).set_points_as_corners(pts)
        self.play(Create(path), run_time=4)
        self.play(Write(self.cap('Số lần tung càng lớn, xác suất thực nghiệm càng gần 0,5', YEL))); self.wait(2)

    def an_similar(self):
        A, B, C = np.array((-5, -1.5, 0)), np.array((-2.5, -1.5, 0)), np.array((-4.3, .5, 0))
        t1 = self.tri(A, B, C, 'ABC'); self.play(Create(t1[0]), FadeIn(t1[1]))
        t2 = t1.copy(); self.play(t2.animate.scale(1.8).move_to(RIGHT*2.5).set_color(ORANGE_), run_time=2)
        self.play(Write(self.cap("△A'B'C' ∽ △ABC: góc bằng nhau, cạnh tỉ lệ k = 1,8", YEL))); self.wait(2)

    def an_pyth(self):
        a, b = 1.5, 2.0; A = np.array((-1, -1, 0)); B = A + UP*a; C = A + RIGHT*b
        tri = Polygon(A, B, C, fill_color=WHITE, fill_opacity=.2, stroke_color=WHITE)
        s1 = Polygon(A, B, B+LEFT*a, A+LEFT*a, fill_color=BLUE_, fill_opacity=.7); s2 = Polygon(A, C, C+DOWN*b, A+DOWN*b, fill_color=GREEN_, fill_opacity=.7)
        d = C - B; n = np.array((d[1], -d[0], 0)); s3 = Polygon(B, C, C-n, B-n, fill_color=ORANGE_, fill_opacity=.7)
        if np.dot(-n, (B+C)/2 - (A+B+C)/3) < 0: s3 = Polygon(B, C, C+n, B+n, fill_color=ORANGE_, fill_opacity=.7)
        g = VGroup(tri, s1, s2, s3).move_to(ORIGIN).scale(.95)
        self.play(Create(g[0])); self.play(FadeIn(g[1]), FadeIn(T('AB²', 24).move_to(g[1]))); self.play(FadeIn(g[2]), FadeIn(T('AC²', 24).move_to(g[2]))); self.play(FadeIn(g[3]), FadeIn(T('BC²', 24).move_to(g[3])))
        self.play(Write(self.cap('BC² = AB² + AC²  (tam giác vuông tại A)', YEL))); self.wait(2.5)

    def an_homothety(self):
        O = np.array((-5, -2, 0)); sq = Polygon(*[O + np.array(p) for p in [(2, .5, 0), (3, .4, 0), (3.2, 1.4, 0), (2.2, 1.6, 0)]], color=BLUE_, fill_opacity=.4)
        self.play(FadeIn(Dot(O, color=RED)), FadeIn(T('O', 24).next_to(O, DOWN)), Create(sq))
        img = sq.copy().set_color(ORANGE_); self.play(img.animate.scale(2.2, about_point=O), run_time=2)
        for v_ in sq.get_vertices(): self.add(DashedLine(O, O + (v_-O)*2.2, color=GRAY))
        self.play(Write(self.cap("Hình đồng dạng phối cảnh tâm O, tỉ số k: OM' = k · OM", YEL))); self.wait(2)

    def an_pyramid(self, n=4):
        a = 2.4 if n == 4 else 2.8
        base = [np.array((a/2*math.cos(t), a/2*math.sin(t)*.45 - 1, 0)) for t in ([PI/4+i*PI/2 for i in range(4)] if n == 4 else [-PI/2+i*TAU/3 for i in range(3)])]
        S = np.array((0, 2, 0))
        self.play(Create(Polygon(*base, color=BLUE_, fill_opacity=.4)))
        self.play(*[Create(Line(S, p, color=WHITE)) for p in base])
        self.play(Create(DashedLine(S, np.array((0, -1, 0)), color=YEL)), FadeIn(T('h', 26, YEL).next_to(np.array((0, .5, 0)), RIGHT, buff=.1)))
        M = (base[0] + base[1]) / 2; self.play(Create(Line(S, M, color=RED)), FadeIn(T('d', 26, RED).next_to((S+M)/2, RIGHT, buff=.1)))
        self.play(Write(self.cap('Sxq = p · d (p: nửa chu vi đáy, d: trung đoạn);  V = ⅓ · S đáy · h', YEL))); self.wait(2.5)

