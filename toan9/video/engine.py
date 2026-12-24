"""Dựng video lý thuyết Toán 9 bằng Manim (chữ Pango, không cần LaTeX).
Chạy: LESSON=b1 manim -ql engine.py Lesson"""
import os, sys, math, random, textwrap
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
    g = VGroup(*[T('\n'.join(textwrap.wrap(l, 64)) or l, size, color, line_spacing=.8) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=.22)
    if g.width > width: g.scale_to_fit_width(width)
    return g

ANIM_INTRO = {
 'lineeq': 'Các em quan sát tập nghiệm của phương trình trên mặt phẳng tọa độ.',
 'system:cat': 'Mỗi phương trình của hệ được biểu diễn bởi một đường thẳng.',
 'system:song': 'Trường hợp hai đường thẳng song song.',
 'cars': 'Hai xe đi ngược chiều nhau và gặp nhau trên đường.',
 'prod': 'Đồ thị sau giúp ta thấy khi nào tích bằng không.',
 'ineq': 'Các em quan sát vị trí của a và bê trên trục số.',
 'ray': 'Tập nghiệm của bất phương trình là một phần của trục số.',
 'root': 'Căn bậc hai chính là độ dài cạnh của hình vuông.',
 'rootmul': 'Các em quan sát các hình vuông và hình chữ nhật.',
 'spiral': 'Xoắn ốc gồm các tam giác vuông cho ta các đoạn thẳng có độ dài là căn bậc hai.',
 'cbrt': 'Căn bậc ba chính là độ dài cạnh của hình lập phương.',
 'trig': 'Các em quan sát tam giác vuông và ba cạnh của nó.',
 'tower': 'Cùng đo chiều cao một ngọn tháp mà không cần trèo lên đỉnh.',
 'circle': 'Các em quan sát đường tròn và vị trí của các điểm.',
 'chord': 'Các em quan sát dây cung khi góc ở tâm thay đổi.',
 'sector': 'Hình quạt tròn lớn dần theo số đo của cung.',
 'linecircle': 'Đường thẳng di chuyển lại gần rồi ra xa tâm đường tròn.',
 'twocircles': 'Một đường tròn chuyển động lại gần đường tròn kia.',
 'parabola': 'Các em quan sát đồ thị khi hệ số a thay đổi.',
 'quad': 'Số nghiệm bằng số giao điểm của parabol với trục hoành.',
 'viete': 'Hai số có tổng và tích cho trước giống như hai cạnh của một hình chữ nhật.',
 'garden': 'Cùng tìm kích thước một mảnh vườn.',
 'bars': 'Từ bảng tần số, ta vẽ biểu đồ cột.',
 'pie': 'Biểu đồ hình quạt tròn cho biết tỉ lệ của từng phần.',
 'histo': 'Với dữ liệu ghép nhóm, các cột nằm liền nhau.',
 'grid': 'Bảng sau liệt kê mọi kết quả khi gieo hai con xúc xắc.',
 'urn': 'Cùng lấy ngẫu nhiên một viên bi từ trong hộp.',
 'inscribed': 'Các em quan sát điểm M chạy trên đường tròn.',
 'tricircle': 'Các em quan sát hai đường tròn gắn với một tam giác.',
 'cyclic': 'Các em quan sát tứ giác có bốn đỉnh nằm trên đường tròn.',
 'polygon': 'Cùng quay một lục giác đều quanh tâm của nó.',
 'cylcone': 'Các em quan sát hình trụ và hình nón có cùng đáy, cùng chiều cao.',
 'sphere': 'Các em quan sát hình cầu và một mặt phẳng cắt nó.',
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
        body = VGroup(*[T('\n   '.join(textwrap.wrap('• ' + l, 64)), 28, line_spacing=.8) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=.3).next_to(h, DOWN, buff=.4)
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

    def pt(self, O, R, deg): return O + R * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg)), 0])

    def lab(self, s, p, d=UP, size=26, color=WHITE): return T(s, size, color).next_to(p, d, buff=.15)

    def axes(self, xm=5, ym=4, sx=8, sy=5.2):
        ax = Axes(x_range=[-xm, xm, 1], y_range=[-ym, ym, 1], x_length=sx, y_length=sy, axis_config={'include_numbers': False}).shift(DOWN*.25)
        ax.add(*[T(str(i), 17, GRAY_B).next_to(ax.c2p(i, 0), DOWN, buff=.1) for i in range(-xm, xm + 1) if i],
               *[T(str(j), 17, GRAY_B).next_to(ax.c2p(0, j), LEFT, buff=.1) for j in range(-ym, ym + 1) if j],
               T('x', 20, GRAY_B).next_to(ax.c2p(xm, 0), UP, buff=.12), T('y', 20, GRAY_B).next_to(ax.c2p(0, ym), RIGHT, buff=.12))
        return ax

    def seg(self, ax, a, b, col, ym=4, xm=5):
        """đường thẳng y = ax + b trong khung"""
        xs = [-xm, xm]
        if abs(a) > 1e-9: xs = [max(-xm, min((ym - b)/a, (-ym - b)/a)), min(xm, max((ym - b)/a, (-ym - b)/a))]
        return Line(ax.c2p(xs[0], a*xs[0] + b), ax.c2p(xs[1], a*xs[1] + b), color=col, stroke_width=5)

    def msg(self, *lines):
        """lần lượt hiện các dòng chú thích ở đáy"""
        old = None
        for l in lines:
            c = self.cap(l, YEL)
            if old: self.play(FadeOut(old), run_time=.3)
            self.play(Write(c), run_time=1.2); self.flush(); self.wait(.6); old = c

    def nline(self, lo=-6, hi=6, y=0, u=1.0):
        P = lambda x: np.array([x*u, y, 0])
        g = VGroup(Arrow(P(lo - .6), P(hi + .8), buff=0, stroke_width=4, max_tip_length_to_length_ratio=.02, color=GRAY_A))
        for i in range(lo, hi + 1): g.add(Line(P(i) + UP*.1, P(i) + DOWN*.1, color=GRAY_A), T(str(i).replace('-', '−'), 20, GRAY_B).next_to(P(i), DOWN, buff=.2))
        return g, P

    # Chương I
    def an_lineeq(self):
        ax = self.axes(); self.play(Create(ax), run_time=1)
        l = self.seg(ax, -.5, 2, BLUE_); x = ValueTracker(-3)
        self.play(Create(l)); self.add(T('x + 2y = 4', 26, BLUE_).move_to(ax.c2p(-3.4, 2.7)))
        d = always_redraw(lambda: Dot(ax.c2p(x.get_value(), 2 - x.get_value()/2), color=YEL, radius=.1))
        self.play(FadeIn(d)); self.msg('Mỗi điểm trên đường thẳng ứng với một nghiệm (x; y)')
        self.play(x.animate.set_value(4), run_time=3); self.play(x.animate.set_value(2), run_time=1)
        self.clear_cap(); self.msg('Ví dụ x = 2, y = 1 là một nghiệm: 2 + 2 · 1 = 4')

    def clear_cap(self):
        ms = [m for m in self.mobjects if isinstance(m, Text) and m.get_center()[1] < -3.2]
        if ms: self.play(*[FadeOut(m) for m in ms], run_time=.3)

    def an_system(self, kind='cat'):
        ax = self.axes(); self.play(Create(ax), run_time=1)
        if kind == 'cat':
            a, b = self.seg(ax, -1, 3, BLUE_), self.seg(ax, 2, 0, ORANGE_)
            self.play(Create(a), FadeIn(T('x + y = 3', 24, BLUE_).move_to(ax.c2p(-3.2, 3.4)))); self.play(Create(b), FadeIn(T('2x − y = 0', 24, ORANGE_).move_to(ax.c2p(3.6, 3.4))))
            P = ax.c2p(1, 2); self.play(FadeIn(Dot(P, color=YEL, radius=.12)), Create(DashedLine(P, ax.c2p(1, 0), color=YEL)), Create(DashedLine(P, ax.c2p(0, 2), color=YEL)))
            self.msg('Hai đường thẳng cắt nhau tại (1; 2): hệ có nghiệm duy nhất')
        else:
            self.play(Create(self.seg(ax, 1, 2, BLUE_)), Create(self.seg(ax, 1, -1, ORANGE_)))
            self.msg('Hai đường thẳng song song: hệ vô nghiệm', 'Hai đường thẳng trùng nhau: hệ có vô số nghiệm')

    def an_cars(self):
        L, R = LEFT*5.5, RIGHT*5.5; self.play(Create(Line(L, R, color=GRAY, stroke_width=8)), FadeIn(self.lab('A', L, DOWN)), FadeIn(self.lab('B', R, DOWN)))
        def car(c): return VGroup(RoundedRectangle(width=1, height=.4, corner_radius=.1, fill_color=c, fill_opacity=1, stroke_width=0), RoundedRectangle(width=.55, height=.35, corner_radius=.1, fill_color=WHITE, fill_opacity=.9, stroke_width=0).shift(UP*.33), Dot(LEFT*.28 + DOWN*.22, radius=.12, color=GRAY_A), Dot(RIGHT*.28 + DOWN*.22, radius=.12, color=GRAY_A))
        a, b = car(BLUE_).move_to(L + UP*.5), car(ORANGE_).move_to(R + UP*.5); self.play(FadeIn(a), FadeIn(b))
        self.play(FadeIn(T('x km/h', 24, BLUE_).move_to(L + UP*1.5 + RIGHT*.4)), FadeIn(T('y km/h', 24, ORANGE_).move_to(R + UP*1.5 + LEFT*.4)))
        M = L + RIGHT*11*.55
        self.play(a.animate.move_to(M + UP*.5 + LEFT*.55), b.animate.move_to(M + UP*.5 + RIGHT*.55), run_time=3, rate_func=linear)
        self.play(FadeIn(BraceBetweenPoints(L + DOWN*.6, M + DOWN*.6, color=BLUE_)), FadeIn(BraceBetweenPoints(M + DOWN*.6, R + DOWN*.6, color=ORANGE_)))
        self.play(FadeIn(T('2x', 28, BLUE_).move_to((L + M)/2 + DOWN*1.3)), FadeIn(T('2y', 28, ORANGE_).move_to((R + M)/2 + DOWN*1.3)))
        self.msg('Gặp nhau sau 2 giờ: 2x + 2y = quãng đường AB')

    # Chương II
    def an_prod(self):
        ax = self.axes(5, 4); self.play(Create(ax), run_time=1)
        self.play(Create(ax.plot(lambda x: (x - 2)*(x + 1), x_range=[-1.94, 2.94], color=BLUE_).set_stroke(width=5)))
        self.play(FadeIn(Dot(ax.c2p(2, 0), color=YEL, radius=.12)), FadeIn(Dot(ax.c2p(-1, 0), color=YEL, radius=.12)))
        self.msg('(x − 2)(x + 1) = 0 khi x = 2 hoặc x = −1')

    def an_ineq(self):
        g1, P = self.nline(y=1.4, u=.85); g2, Q_ = self.nline(y=-1.2, u=.85); self.play(FadeIn(g1))
        A, B = Dot(P(-1), color=BLUE_, radius=.13), Dot(P(2), color=ORANGE_, radius=.13); la, lb = self.lab('a', A, UP, 28, BLUE_), self.lab('b', B, UP, 28, ORANGE_)
        self.play(FadeIn(A, B, la, lb)); self.msg('a = −1 nằm bên trái b = 2 nên a < b')
        self.play(FadeIn(g2)); A2, B2 = A.copy(), B.copy()
        self.play(A2.animate.move_to(Q_(2)), B2.animate.move_to(Q_(-4)), run_time=2)
        self.play(FadeIn(self.lab('−2a', A2, UP, 26, BLUE_)), FadeIn(self.lab('−2b', B2, UP, 26, ORANGE_)))
        self.clear_cap(); self.msg('Nhân với −2: hai điểm đổi bên, −2a > −2b')

    def an_ray(self):
        g, P = self.nline(u=.95); self.play(FadeIn(g))
        r = Line(P(2), P(6.6), color=GREEN_, stroke_width=14); o = Circle(.14, color=YEL, fill_color='#0f1626', fill_opacity=1).move_to(P(2))
        self.play(Create(r)); self.play(FadeIn(o)); self.msg('2x − 4 > 0 có nghiệm x > 2: không lấy điểm 2')
        self.play(o.animate.set_fill(YEL)); self.clear_cap(); self.msg('Nếu là x ≥ 2 thì lấy cả điểm 2')

    # Chương III
    def an_root(self):
        side = 3.2; sq = Square(side, fill_color=BLUE_, fill_opacity=.7, stroke_color=WHITE); grid = VGroup(*[Line(sq.get_corner(DL) + RIGHT*side*i/3, sq.get_corner(UL) + RIGHT*side*i/3) for i in (1, 2)], *[Line(sq.get_corner(DL) + UP*side*i/3, sq.get_corner(DR) + UP*side*i/3) for i in (1, 2)])
        self.play(FadeIn(sq)); self.play(Create(grid)); br = Brace(sq, RIGHT); self.play(FadeIn(br), FadeIn(T('√9 = 3', 30, YEL).next_to(br, RIGHT)), FadeIn(T('S = 9', 30).next_to(sq, LEFT, buff=.4)))
        self.msg('Hình vuông có diện tích 9 thì cạnh bằng √9 = 3')

    def an_rootmul(self):
        a = Square(1.6, fill_color=BLUE_, fill_opacity=.8).move_to(LEFT*4.3); b = Square(2.4, fill_color=ORANGE_, fill_opacity=.8).move_to(LEFT*1.2)
        c = Rectangle(width=2.4, height=1.6, fill_color=GREEN_, fill_opacity=.8).move_to(RIGHT*3.2)
        self.play(FadeIn(a), FadeIn(T('a = 4', 26).move_to(a))); self.play(FadeIn(b), FadeIn(T('b = 9', 26).move_to(b)))
        self.play(FadeIn(c), FadeIn(self.lab('√9 = 3', c.get_bottom(), DOWN)), FadeIn(self.lab('√4 = 2', c.get_left(), LEFT)))
        self.play(FadeIn(T('S = 6', 28).move_to(c))); self.msg('√4 · √9 = 2 · 3 = 6 và √(4 · 9) = √36 = 6')

    def an_spiral(self):
        O = np.array([.8, -.7, 0]); u = 1.0; ang = 0; cols = [BLUE_, ORANGE_, GREEN_, PURPLE_]
        for i in range(1, 9):
            r = math.sqrt(i)*u; P = O + r*np.array([math.cos(ang), math.sin(ang), 0]); na = ang + math.atan(1/math.sqrt(i)); Q_ = O + math.sqrt(i + 1)*u*np.array([math.cos(na), math.sin(na), 0])
            t = Polygon(O, P, Q_, fill_color=cols[i % 4], fill_opacity=.55, stroke_color=WHITE, stroke_width=2)
            self.play(FadeIn(t), FadeIn(T('√%d' % (i + 1), 22).move_to(O + (math.sqrt(i + 1)*u + .35)*np.array([math.cos(na), math.sin(na), 0]))), run_time=.5); ang = na
        self.msg('Cạnh huyền thứ bảy bằng √8 = 2√2')

    def cube(self, p, s, col):
        f = Square(s, fill_color=col, fill_opacity=.85, stroke_color=WHITE).move_to(p); k = np.array([s*.4, s*.32, 0])
        top = Polygon(f.get_corner(UL), f.get_corner(UR), f.get_corner(UR) + k, f.get_corner(UL) + k, fill_color=col, fill_opacity=.6, stroke_color=WHITE)
        side = Polygon(f.get_corner(UR), f.get_corner(DR), f.get_corner(DR) + k, f.get_corner(UR) + k, fill_color=col, fill_opacity=.45, stroke_color=WHITE)
        return VGroup(f, top, side)

    def an_cbrt(self):
        g = VGroup(*[self.cube(ORIGIN, s, c) for s, c in ((.7, BLUE_), (1.4, ORANGE_), (2.1, GREEN_))]).arrange(RIGHT, buff=1.3, aligned_edge=DOWN).shift(UP*.3)
        for q, t in zip(g, ('V = 1, cạnh 1', 'V = 8, cạnh 2', 'V = 27, cạnh 3')): self.play(FadeIn(q), FadeIn(self.lab(t, q.get_bottom(), DOWN, 24)), run_time=.9)
        self.msg('∛27 = 3 vì 3³ = 27; tương tự ∛(−8) = −2')

    # Chương IV
    def an_trig(self):
        B, A, C = np.array([-3, -1.8, 0]), np.array([2.2, -1.8, 0]), np.array([2.2, 1.6, 0])
        self.play(Create(Polygon(A, B, C, fill_color=BLUE_, fill_opacity=.3, stroke_color=WHITE)), FadeIn(self.lab('A', A, DR), self.lab('B', B, DL), self.lab('C', C, UR)))
        self.play(Create(RightAngle(Line(A, B), Line(A, C), length=.3)), FadeIn(Sector(radius=.8, angle=math.atan2(3.4, 5.2), color=YEL, fill_opacity=.6).shift(B)))
        self.play(FadeIn(T('huyền', 26, PURPLE_).move_to((B + C)/2 + UL*.4)), FadeIn(T('đối', 26, ORANGE_).next_to((A + C)/2, RIGHT)), FadeIn(T('kề', 26, GREEN_).next_to((A + B)/2, DOWN)))
        self.msg('sin B = cạnh đối chia cạnh huyền', 'cos B = cạnh kề chia cạnh huyền', 'tan B = cạnh đối chia cạnh kề')

    def an_tower(self):
        G = -1.9; A, H, S = np.array([-4, G + .5, 0]), np.array([3, G + .5, 0]), np.array([3, 2, 0])
        self.play(Create(Line([-6, G, 0], [6, G, 0], color=GREEN_, stroke_width=6)), FadeIn(Polygon([2.6, G, 0], [3.4, G, 0], [3.12, 2, 0], [2.88, 2, 0], fill_color=ORANGE_, fill_opacity=.8, stroke_color=WHITE)))
        self.play(Create(Line(A + DOWN*.5, A, color=WHITE, stroke_width=6))); self.play(Create(DashedLine(A, H, color=GRAY_A)), Create(Line(A, S, color=YEL)))
        self.play(FadeIn(Sector(radius=1, angle=math.atan2(S[1] - A[1], 7), color=YEL, fill_opacity=.5).shift(A)), FadeIn(T('α', 26, YEL).move_to(A + RIGHT*1.4 + UP*.35)), FadeIn(self.lab('d', (A + H)/2, DOWN)), FadeIn(T('h', 28).move_to([3.9, 0, 0])))
        self.msg('Chiều cao tháp h = d · tan α + chiều cao giác kế')

    # Chương V
    def an_circle(self):
        O = UP*.1; self.play(Create(Circle(1.9, color=BLUE_).move_to(O)), FadeIn(Dot(O, color=RED)), FadeIn(self.lab('O', O, DL, 24)))
        for d, r, n, c in ((40, 1, 'M', GREEN_), (150, 1.9, 'N', YEL), (-20, 3.1, 'P', ORANGE_)):
            p = self.pt(O, r, d); self.play(Create(DashedLine(O, p, color=c)), FadeIn(Dot(p, color=c)), FadeIn(self.lab(n, p, UP, 24)), run_time=.8)
        self.msg('OM < R: nằm trong;  ON = R: nằm trên;  OP > R: nằm ngoài', 'Tâm là tâm đối xứng, mỗi đường kính là một trục đối xứng')

    def an_chord(self):
        O = UP*.1; R = 2.1; k = ValueTracker(60); self.play(Create(Circle(R, color=GRAY_A).move_to(O)), FadeIn(Dot(O, color=RED)))
        f = lambda: VGroup(Line(O, self.pt(O, R, 90 - k.get_value()/2)), Line(O, self.pt(O, R, 90 + k.get_value()/2)), Line(self.pt(O, R, 90 - k.get_value()/2), self.pt(O, R, 90 + k.get_value()/2), color=GREEN_, stroke_width=6),
             Arc(radius=R, start_angle=math.radians(90 - k.get_value()/2), angle=math.radians(k.get_value()), color=ORANGE_, stroke_width=9).shift(O),
             T('A', 24).move_to(self.pt(O, R + .3, 90 + k.get_value()/2)), T('B', 24).move_to(self.pt(O, R + .3, 90 - k.get_value()/2)), T('%d°' % round(k.get_value()), 22, YEL).move_to(O + DOWN*.35))
        g = always_redraw(f); self.add(g); self.msg('Số đo cung nhỏ AB bằng số đo góc ở tâm AOB')
        self.play(k.animate.set_value(180), run_time=3); self.clear_cap(); self.msg('Khi góc bằng 180°, dây AB là đường kính: dây lớn nhất')

    def an_sector(self):
        O = UP*.1; R = 2.1; k = ValueTracker(10); self.play(Create(Circle(R, color=GRAY_A).move_to(O)))
        self.add(always_redraw(lambda: VGroup(Sector(radius=R, angle=math.radians(k.get_value()), color=BLUE_, fill_opacity=.75).shift(O), Arc(radius=R, angle=math.radians(k.get_value()), color=ORANGE_, stroke_width=9).shift(O), T('n = %d°' % round(k.get_value()), 26, YEL).move_to(LEFT*4.6))))
        self.play(k.animate.set_value(120), run_time=2.5); self.msg('Cung n° dài n/360 của cả đường tròn', 'Hình quạt n° chiếm n/360 của cả hình tròn')
        self.play(k.animate.set_value(300), run_time=2)

    def an_linecircle(self):
        O = UP*.6; R = 1.5; y = ValueTracker(.6); self.play(Create(Circle(R, color=BLUE_).move_to(O)), FadeIn(Dot(O, color=RED)), FadeIn(self.lab('O', O, UP, 24)))
        def f():
            d = y.get_value(); g = VGroup(Line([-5, O[1] - d, 0], [5, O[1] - d, 0], color=ORANGE_, stroke_width=5), DashedLine(O, O + DOWN*d, color=YEL), T('d', 24, YEL).move_to(O + DOWN*d/2 + RIGHT*.25))
            if d <= R + .005:
                h = math.sqrt(max(0, R*R - d*d)); g.add(Dot(O + DOWN*d + LEFT*h, color=GREEN_), Dot(O + DOWN*d + RIGHT*h, color=GREEN_))
            return g
        self.add(always_redraw(f)); self.msg('d < R: đường thẳng cắt đường tròn tại hai điểm')
        self.play(y.animate.set_value(R), run_time=2); self.clear_cap(); self.msg('d = R: tiếp xúc, đường thẳng là tiếp tuyến')
        self.play(y.animate.set_value(2.2), run_time=1.5); self.clear_cap(); self.msg('d > R: không có điểm chung')

    def an_twocircles(self):
        O = LEFT*2 + UP*.3; R, r = 1.7, 1.0; x = ValueTracker(4.2); self.play(Create(Circle(R, color=BLUE_, fill_opacity=.2).move_to(O)), FadeIn(Dot(O, color=BLUE_)))
        self.add(always_redraw(lambda: VGroup(Circle(r, color=ORANGE_, fill_opacity=.2).move_to(O + RIGHT*x.get_value()), Dot(O + RIGHT*x.get_value(), color=ORANGE_), DashedLine(O, O + RIGHT*x.get_value(), color=YEL))))
        self.msg('OO′ > R + r: hai đường tròn ở ngoài nhau')
        for v_, t in ((2.7, 'OO′ = R + r: tiếp xúc ngoài'), (1.8, 'R − r < OO′ < R + r: cắt nhau tại hai điểm'), (.7, 'OO′ = R − r: tiếp xúc trong'), (.3, 'OO′ < R − r: đựng nhau')):
            self.play(x.animate.set_value(v_), run_time=1.4); self.clear_cap(); self.msg(t)

    # Chương VI
    def an_parabola(self):
        ax = self.axes(5, 4); self.play(Create(ax), run_time=1); a = ValueTracker(1)
        self.add(always_redraw(lambda: ax.plot(lambda x: a.get_value()*x*x, x_range=[-min(5, math.sqrt(4/abs(a.get_value()))), min(5, math.sqrt(4/abs(a.get_value())))], color=BLUE_ if a.get_value() > 0 else ORANGE_).set_stroke(width=5)))
        self.msg('a > 0: parabol nằm phía trên trục hoành'); self.play(a.animate.set_value(.25), run_time=2); self.play(a.animate.set_value(2), run_time=1.5)
        a.set_value(-1); self.clear_cap(); self.msg('a < 0: parabol nằm phía dưới trục hoành'); self.play(a.animate.set_value(-.3), run_time=1.5)

    def an_quad(self):
        ax = self.axes(5, 4); self.play(Create(ax), run_time=1); c = ValueTracker(-3)
        def f():
            v_ = c.get_value(); D = 1 - v_; w = math.sqrt(4 + 1 - v_); g = VGroup(ax.plot(lambda x: x*x - 2*x + v_, x_range=[1 - w, 1 + w], color=BLUE_).set_stroke(width=5))
            if D >= -.01: q = math.sqrt(max(0, D)); g.add(Dot(ax.c2p(1 - q, 0), color=YEL, radius=.12), Dot(ax.c2p(1 + q, 0), color=YEL, radius=.12))
            return g
        self.add(always_redraw(f)); self.msg('Δ > 0: hai nghiệm phân biệt')
        self.play(c.animate.set_value(1), run_time=2.5); self.clear_cap(); self.msg('Δ = 0: nghiệm kép')
        self.play(c.animate.set_value(2.5), run_time=1.5); self.clear_cap(); self.msg('Δ < 0: vô nghiệm')

    def an_viete(self):
        u = ValueTracker(1); k = .7
        self.add(always_redraw(lambda: (lambda w, h: VGroup(Rectangle(width=w*k, height=h*k, fill_color=BLUE_, fill_opacity=.7, stroke_color=WHITE).move_to(UP*.2), T('%s' % f'{w:.1f}'.replace('.', ','), 26).move_to(UP*.2 + UP*(h*k/2 + .3)), T(f'{h:.1f}'.replace('.', ','), 26).move_to(UP*.2 + LEFT*(w*k/2 + .5)), T('S = ' + f'{w*h:.1f}'.replace('.', ','), 28, YEL).move_to(RIGHT*4.8)))(7 - u.get_value(), u.get_value())))
        self.msg('Hai cạnh có tổng bằng 7, tìm để diện tích bằng 12'); self.play(u.animate.set_value(3), run_time=3)
        self.clear_cap(); self.msg('Hai cạnh 3 và 4 là nghiệm của x² − 7x + 12 = 0')

    def an_garden(self):
        r = Rectangle(width=5, height=3, fill_color=GREEN_, fill_opacity=.5, stroke_color=ORANGE_, stroke_width=8).shift(UP*.3); self.play(Create(r))
        self.play(FadeIn(self.lab('x + 4', r.get_top(), UP)), FadeIn(self.lab('x', r.get_left(), LEFT)), FadeIn(T('S = 140 m²', 30).move_to(r)))
        self.msg('x(x + 4) = 140', 'x² + 4x − 140 = 0 có nghiệm x = 10 và x = −14', 'Chiều rộng phải dương nên nhận x = 10')

    # Chương VII
    def chart(self, vals, names, touch=False, suf=''):
        k = 3.2/max(vals); w = 1.1; gap = 0 if touch else .45; n = len(vals); x0 = -(n*w + (n - 1)*gap)/2; base = -1.7; cols = [BLUE_, ORANGE_, GREEN_, PURPLE_, '#f6d55c', RED]
        self.play(Create(Line([x0 - .5, base, 0], [-x0 + .5, base, 0], color=GRAY_A)))
        for i, (v_, nm) in enumerate(zip(vals, names)):
            b = Rectangle(width=w, height=v_*k, fill_color=BLUE_ if touch else cols[i % 6], fill_opacity=.85, stroke_color=WHITE, stroke_width=1.5).move_to([x0 + w/2 + i*(w + gap), base + v_*k/2, 0])
            self.play(GrowFromEdge(b, DOWN), FadeIn(T(str(v_) + suf, 22, YEL).next_to(b, UP, buff=.1)), FadeIn(T(nm, 20 if not touch else 16).move_to([b.get_center()[0], base - .3, 0])), run_time=.5)

    def an_bars(self):
        self.chart([5, 8, 12, 10, 5], ['6', '7', '8', '9', '10']); self.msg('Điểm 8 có tần số lớn nhất: 12 học sinh', 'Tổng tần số 5 + 8 + 12 + 10 + 5 = 40')

    def an_pie(self):
        a0 = 90; cols = [BLUE_, ORANGE_, GREEN_, PURPLE_]
        for p, nm, c in ((20, 'Đi bộ', cols[0]), (35, 'Xe đạp', cols[1]), (25, 'Xe buýt', cols[2]), (20, 'Xe máy', cols[3])):
            a = 3.6*p; self.play(FadeIn(Sector(radius=1.9, start_angle=math.radians(a0 - a), angle=math.radians(a), color=c, fill_opacity=.85, stroke_color=WHITE, stroke_width=2).shift(UP*.1)), FadeIn(T(f'{nm} {p}%', 22).move_to(self.pt(UP*.1, 2.9, a0 - a/2))), run_time=.8); a0 -= a
        self.msg('Góc của hình quạt = 360° nhân với tần số tương đối', 'Xe đạp 35%: 360° · 35% = 126°')

    def an_histo(self):
        self.chart([10, 35, 30, 15, 10], ['[150;155)', '[155;160)', '[160;165)', '[165;170)', '[170;175)'], True, '%'); self.msg('Giá trị 160 thuộc nhóm [160; 165), không thuộc nhóm [155; 160)')

    # Chương VIII
    def an_grid(self):
        s = .58; O = np.array([-s*2.5, 1.55, 0]); cells = {}
        g = VGroup(*[T(str(j + 1), 20, ORANGE_).move_to(O + RIGHT*j*s + UP*.55) for j in range(6)], *[T(str(i + 1), 20, BLUE_).move_to(O + DOWN*i*s + LEFT*.55) for i in range(6)])
        for i in range(6):
            for j in range(6): cells[i, j] = Square(s*.92, fill_color=BLUE_, fill_opacity=.35, stroke_color=GRAY_A, stroke_width=1).move_to(O + RIGHT*j*s + DOWN*i*s)
        self.play(FadeIn(g), LaggedStart(*[FadeIn(c) for c in cells.values()], lag_ratio=.03), run_time=2); self.msg('Không gian mẫu có 6 · 6 = 36 kết quả')
        self.play(*[cells[i, 5 - i].animate.set_fill(ORANGE_, .95) for i in range(6)]); self.clear_cap(); self.msg('Tổng số chấm bằng 7: có 6 kết quả thuận lợi')

    def an_urn(self):
        cols = [RED]*3 + [BLUE_]*2 + [WHITE]*5; box = RoundedRectangle(width=5, height=2.6, corner_radius=.3, color=GRAY_A).shift(UP*.1)
        balls = VGroup(*[Circle(.36, fill_color=c, fill_opacity=1, stroke_width=0) for c in cols]).arrange_in_grid(2, 5, buff=.2).move_to(box); self.play(Create(box), FadeIn(balls))
        self.msg('Hộp có 10 viên bi cùng kích thước: 10 kết quả đồng khả năng'); self.play(*[Circumscribe(balls[i], Circle, color=YEL) for i in range(3)])
        self.clear_cap(); self.msg('Có 3 bi đỏ nên xác suất lấy được bi đỏ là 3/10 = 0,3')

    # Chương IX
    def an_inscribed(self):
        O = UP*.15; R = 2.1; A, B = self.pt(O, R, 215), self.pt(O, R, 325); m = ValueTracker(60)
        self.play(Create(Circle(R, color=GRAY_A).move_to(O)), Create(Arc(radius=R, start_angle=math.radians(215), angle=math.radians(110), color=ORANGE_, stroke_width=9).shift(O)))
        self.play(Create(VGroup(Line(O, A), Line(O, B))), FadeIn(self.lab('A', A, DL), self.lab('B', B, DR), self.lab('O', O, UP, 22), T('110°', 22, YEL).move_to(O + DOWN*.5)))
        self.add(always_redraw(lambda: (lambda M: VGroup(Line(M, A, color=GREEN_, stroke_width=5), Line(M, B, color=GREEN_, stroke_width=5), Dot(M, color=GREEN_), T('M', 24).move_to(self.pt(O, R + .32, m.get_value())), T('55°', 20, GREEN_).move_to(M + (O + DOWN*.6 - M)*.33)))(self.pt(O, R, m.get_value()))))
        self.msg('Góc ở tâm AOB = 110°, góc nội tiếp AMB = 55°'); self.play(m.animate.set_value(150), run_time=2); self.play(m.animate.set_value(20), run_time=2)
        self.clear_cap(); self.msg('M di chuyển, góc AMB không đổi: bằng nửa cung bị chắn')

    def an_tricircle(self):
        A, B, C = np.array([-.6, 2.0, 0]), np.array([-2.2, -1.5, 0]), np.array([2.3, -1.5, 0]); a, b, c = [np.linalg.norm(x) for x in (B - C, C - A, A - B)]
        d = 2*(A[0]*(B[1] - C[1]) + B[0]*(C[1] - A[1]) + C[0]*(A[1] - B[1])); s2 = [np.dot(p, p) for p in (A, B, C)]
        O = np.array([(s2[0]*(B[1] - C[1]) + s2[1]*(C[1] - A[1]) + s2[2]*(A[1] - B[1]))/d, (s2[0]*(C[0] - B[0]) + s2[1]*(A[0] - C[0]) + s2[2]*(B[0] - A[0]))/d, 0])
        I = (a*A + b*B + c*C)/(a + b + c); r = I[1] - B[1]; R = np.linalg.norm(O - A)
        self.play(Create(Polygon(A, B, C, color=WHITE)), FadeIn(self.lab('A', A, UP, 22), self.lab('B', B, DL, 22), self.lab('C', C, DR, 22)))
        self.play(Create(Circle(R, color=ORANGE_).move_to(O)), FadeIn(Dot(O, color=ORANGE_)), FadeIn(self.lab('O', O, UR, 22, ORANGE_))); self.msg('O cách đều ba đỉnh: giao điểm ba đường trung trực')
        self.play(Create(Circle(r, color=GREEN_).move_to(I)), FadeIn(Dot(I, color=GREEN_)), FadeIn(self.lab('I', I, DL, 22, GREEN_))); self.clear_cap(); self.msg('I cách đều ba cạnh: giao điểm ba đường phân giác')

    def an_cyclic(self):
        O = UP*.15; R = 2.1; P = [self.pt(O, R, d) for d in (130, 205, 330, 50)]
        self.play(Create(Circle(R, color=ORANGE_).move_to(O))); self.play(Create(Polygon(*P, fill_color=GREEN_, fill_opacity=.4, stroke_color=WHITE)), *[FadeIn(T(n, 26).move_to(self.pt(O, R + .35, d))) for n, d in zip('ABCD', (130, 205, 330, 50))])
        for i, (t, c) in enumerate((('102,5°', YEL), ('80°', BLUE_), ('77,5°', YEL), ('100°', BLUE_))): self.play(FadeIn(T(t, 20, c).move_to(P[i] + (O - P[i])*.28)), run_time=.5)
        self.msg('Góc A + góc C = 102,5° + 77,5° = 180°', 'Góc B + góc D = 80° + 100° = 180°')

    def an_polygon(self):
        O = UP*.15; h = RegularPolygon(6, radius=2, start_angle=PI/2, fill_color=BLUE_, fill_opacity=.6, stroke_color=WHITE).move_to(O); g = h.copy().set_fill(opacity=0).set_stroke(GRAY, 2)
        d = Dot(self.pt(O, 2, 90), color=RED, radius=.12); self.play(Create(h), FadeIn(Dot(O, color=YEL)), FadeIn(d)); self.add(g); self.msg('Mỗi góc của lục giác đều bằng 120°')
        for _ in range(2): self.play(Rotate(VGroup(h, d), -PI/3, about_point=O), run_time=1.5); self.wait(.3)
        self.clear_cap(); self.msg('Cứ quay 60° quanh tâm, lục giác đều lại trùng với chính nó')

    # Chương X
    def an_cylcone(self):
        def ell(p, w, **k): return Ellipse(width=w, height=w*.3, **k).move_to(p)
        L, R_ = LEFT*3 + DOWN*1.3, RIGHT*3 + DOWN*1.3; H = UP*2.9; w = 2.6
        cyl = VGroup(ell(L, w, color=WHITE, fill_color=BLUE_, fill_opacity=.4), Rectangle(width=w, height=2.9, fill_color=BLUE_, fill_opacity=.4, stroke_width=0).move_to(L + H/2), Line(L + LEFT*w/2, L + LEFT*w/2 + H), Line(L + RIGHT*w/2, L + RIGHT*w/2 + H), ell(L + H, w, color=WHITE, fill_color=BLUE_, fill_opacity=.7))
        con = VGroup(ell(R_, w, color=WHITE, fill_color=ORANGE_, fill_opacity=.5), Polygon(R_ + LEFT*w/2, R_ + RIGHT*w/2, R_ + H, fill_color=ORANGE_, fill_opacity=.45, stroke_width=0), Line(R_ + LEFT*w/2, R_ + H), Line(R_ + RIGHT*w/2, R_ + H))
        self.play(FadeIn(cyl)); self.play(FadeIn(con)); self.play(*[Create(DashedLine(p, p + H, color=YEL)) for p in (L, R_)], *[FadeIn(self.lab('h', p + H/2, LEFT, 24, YEL)) for p in (L, R_)], *[Create(Line(p, p + RIGHT*w/2, color=RED)) for p in (L, R_)], *[FadeIn(self.lab('r', p + RIGHT*w/4, DOWN, 22, RED)) for p in (L, R_)], FadeIn(T('l', 26).move_to(R_ + H/2 + RIGHT*1.0)))
        self.msg('Thể tích hình nón bằng ⅓ thể tích hình trụ cùng đáy, cùng chiều cao')

    def an_sphere(self):
        O = UP*.15; R = 2.0; self.play(FadeIn(Circle(R, color=WHITE, fill_color=BLUE_, fill_opacity=.45).move_to(O)), FadeIn(Ellipse(width=2*R, height=R*.55, color=GRAY_A).move_to(O)), FadeIn(Dot(O, color=RED)))
        d = 1.2; r = math.sqrt(R*R - d*d); C = O + UP*d; self.play(FadeIn(Ellipse(width=2*r, height=r*.5, color=ORANGE_, fill_color=ORANGE_, fill_opacity=.5).move_to(C)))
        self.play(Create(DashedLine(O, C, color=YEL)), Create(Line(C, C + RIGHT*r, color=GREEN_)), Create(Line(O, C + RIGHT*r, color=WHITE)), FadeIn(self.lab('d', (O + C)/2, LEFT, 24, YEL)), FadeIn(self.lab('r', C + RIGHT*r/2, UP, 24, GREEN_)), FadeIn(self.lab('R', (O + C + RIGHT*r)/2, DR, 24)))
        self.msg('Mặt phẳng cắt hình cầu theo một hình tròn', 'Bán kính hình tròn đó: r² = R² − d²')
