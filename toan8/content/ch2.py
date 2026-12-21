# Chương II. Hằng đẳng thức đáng nhớ và ứng dụng
L = []
L.append(dict(id='b6', chap=2, title='Bài 6. Hiệu hai bình phương. Bình phương của một tổng hay một hiệu', model='square_sum',
goals=['Nhận biết hằng đẳng thức; mô tả các hằng đẳng thức bình phương và hiệu hai bình phương.', 'Vận dụng để tính nhanh, rút gọn.'],
theory=[
r'<p><b>Hằng đẳng thức</b> là đẳng thức mà hai vế luôn có cùng giá trị với mọi giá trị của biến.</p>',
r'<div class="box">$$a^2-b^2=(a-b)(a+b)$$ $$(a+b)^2=a^2+2ab+b^2$$ $$(a-b)^2=a^2-2ab+b^2$$</div>',
r'<p><b>Ý nghĩa hình học:</b> hình vuông cạnh $a+b$ gồm hình vuông $a^2$, hình vuông $b^2$ và hai hình chữ nhật $ab$.</p>',
r'<p>Tính nhanh: $99^2=(100-1)^2=10000-200+1=9801$; $\ 51\cdot49=50^2-1=2499$.</p>'],
mistakes=[r'$(a+b)^2=a^2+b^2$ (thiếu $2ab$).', r'$(a-b)^2=a^2-b^2$.'],
examples=[
dict(q=r'Khai triển $(2x+3)^2$.', a=r'$4x^2+12x+9$.'),
dict(q=r'Tính nhanh $102\cdot98$.', a=r'$100^2-2^2=9996$.')],
ex=[
dict(t='num', q=r'Tính nhanh $101^2$.', a=10201, e=r'$10000+200+1$.'),
dict(t='num', q=r'Tính nhanh $53\cdot47$.', a=2491, e=r'$2500-9$.'),
dict(t='num', q=r'$(x-3)^2=x^2+bx+9$. $b=$', a=-6, e=r'$-2\cdot3$.'),
dict(t='mc', q=r'$x^2-16=$', c=[r'$(x-4)^2$',r'$(x-4)(x+4)$',r'$(x-8)(x+8)$',r'$(x+4)^2$'], a=1, e='Hiệu hai bình phương.'),
dict(t='num', q=r'Giá trị $x^2+6x+9$ tại $x=97$?', a=10000, e=r'$(x+3)^2=100^2$.'),
dict(t='tf', q=r'$(a-b)^2=(b-a)^2$.', a=True, e='Bình phương hai số đối bằng nhau.')]))

L.append(dict(id='b7', chap=2, title='Bài 7. Lập phương của một tổng hay một hiệu', model='cube_sum',
goals=['Mô tả hằng đẳng thức lập phương của một tổng, một hiệu.'],
theory=[
r'<div class="box">$$(a+b)^3=a^3+3a^2b+3ab^2+b^3$$ $$(a-b)^3=a^3-3a^2b+3ab^2-b^3$$</div>',
r'<p><b>Ý nghĩa hình học:</b> khối lập phương cạnh $a+b$ được chia thành: $1$ khối $a^3$, $3$ khối hộp $a^2b$, $3$ khối hộp $ab^2$ và $1$ khối $b^3$.</p>'],
mistakes=[r'$(a+b)^3=a^3+b^3$.', r'Sai dấu trong $(a-b)^3$: dấu xen kẽ $+,-,+,-$.'],
examples=[
dict(q=r'Khai triển $(x+2)^3$.', a=r'$x^3+6x^2+12x+8$.'),
dict(q=r'Viết $x^3-3x^2+3x-1$ dưới dạng lập phương.', a=r'$(x-1)^3$.')],
ex=[
dict(t='num', q=r'$(x+1)^3=x^3+ax^2+bx+1$. Tính $a+b$.', a=6, e='$3+3$.'),
dict(t='num', q=r'Tính $11^3$ bằng $(10+1)^3$.', a=1331, e=r'$1000+300+30+1$.'),
dict(t='num', q=r'$(x-2)^3$: hệ số của $x^2$?', a=-6, e=r'$-3\cdot2$.'),
dict(t='num', q=r'Giá trị $x^3+3x^2+3x+1$ tại $x=9$?', a=1000, e=r'$(x+1)^3$.'),
dict(t='tf', q=r'$(a-b)^3=-(b-a)^3$.', a=True, e='Lập phương giữ dấu.')]))

L.append(dict(id='b8', chap=2, title='Bài 8. Tổng và hiệu hai lập phương', model='cube_diff',
goals=['Mô tả hằng đẳng thức tổng, hiệu hai lập phương.'],
theory=[
r'<div class="box">$$a^3+b^3=(a+b)(a^2-ab+b^2)$$ $$a^3-b^3=(a-b)(a^2+ab+b^2)$$</div>',
r'<p>$a^2-ab+b^2$ gọi là <i>bình phương thiếu</i> của hiệu (thiếu hệ số $2$).</p>'],
mistakes=[r'Nhầm $a^2-ab+b^2$ với $(a-b)^2$.'],
examples=[
dict(q=r'Viết $x^3+8$ thành tích.', a=r'$(x+2)(x^2-2x+4)$.')],
ex=[
dict(t='mc', q=r'$x^3-27=$', c=[r'$(x-3)(x^2+3x+9)$',r'$(x-3)(x^2-3x+9)$',r'$(x-3)^3$',r'$(x+3)(x^2-3x+9)$'], a=0, e='Hiệu hai lập phương.'),
dict(t='num', q=r'Giá trị $(x+1)(x^2-x+1)$ tại $x=4$?', a=65, e=r'$x^3+1$.'),
dict(t='num', q=r'Rút gọn $(x-2)(x^2+2x+4)-x^3$.', a=-8, e=r'$x^3-8-x^3$.'),
dict(t='tf', q=r'$a^3+b^3=(a+b)^3$.', a=False, e=r'Thiếu $3a^2b+3ab^2$.')]))

L.append(dict(id='ltc2a', chap=2, title='Luyện tập chung (Bài 6–8)', model='cube_sum',
goals=['Ôn bảy hằng đẳng thức.'], theory=[r'<p>Bảy hằng đẳng thức đáng nhớ: $(a\pm b)^2$, $a^2-b^2$, $(a\pm b)^3$, $a^3\pm b^3$.</p>'], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Giá trị $x^2-10x+25$ tại $x=105$?', a=10000, e=r'$(x-5)^2$.'),
dict(t='num', q=r'Rút gọn $(x+3)^2-(x-3)^2=kx$. $k=$', a=12, e=r'$4\cdot3x$.'),
dict(t='num', q=r'Tính $(a+b)^2$ biết $a-b=3$, $ab=4$.', a=25, e=r'$(a-b)^2+4ab=9+16$.'),
dict(t='num', q=r'Tính $a^3+b^3$ biết $a+b=5$, $ab=6$.', a=35, e=r'$(a+b)^3-3ab(a+b)=125-90$.')]))

L.append(dict(id='b9', chap=2, title='Bài 9. Phân tích đa thức thành nhân tử', model='factor',
goals=['Phân tích đa thức thành nhân tử bằng: đặt nhân tử chung, dùng hằng đẳng thức, nhóm hạng tử.'],
theory=[
r'<p><b>Phân tích đa thức thành nhân tử</b> là biến đổi đa thức thành một tích của những đa thức.</p>',
r'<div class="box"><b>Ba phương pháp:</b><br>1) Đặt nhân tử chung: $AB+AC=A(B+C)$.<br>2) Dùng hằng đẳng thức: $x^2-9=(x-3)(x+3)$.<br>3) Nhóm hạng tử: $xy+x+y+1=x(y+1)+(y+1)=(x+1)(y+1)$.</div>',
r'<p>Ứng dụng: giải phương trình tích $A\cdot B=0\Leftrightarrow A=0$ hoặc $B=0$; tính nhanh.</p>'],
mistakes=['Đặt nhân tử chung nhưng quên số 1: $x^2+x=x(x+1)$, không phải $x\cdot x$.'],
examples=[
dict(q=r'Phân tích $x^3-4x$.', a=r'$x(x^2-4)=x(x-2)(x+2)$.'),
dict(q=r'Phân tích $x^2-2x+1-y^2$.', a=r'$(x-1)^2-y^2=(x-1-y)(x-1+y)$.')],
ex=[
dict(t='mc', q=r'$3x^2-6x=$', c=[r'$3x(x-2)$',r'$3(x^2-6x)$',r'$x(3x-6x)$',r'$3x(x-6)$'], a=0, e='Nhân tử chung $3x$.'),
dict(t='num', q=r'Tìm $x>0$: $x^2-25=0$.', a=5, e=r'$(x-5)(x+5)=0$.'),
dict(t='num', q=r'Tìm $x\ne0$: $x^2-7x=0$.', a=7, e=r'$x(x-7)=0$.'),
dict(t='num', q=r'Tính nhanh $37\cdot 63+37\cdot 37$.', a=3700, e=r'$37\cdot100$.'),
dict(t='mc', q=r'$ax+ay+bx+by=$', c=[r'$(a+b)(x+y)$',r'$(a+x)(b+y)$',r'$ab(x+y)$',r'$(a-b)(x-y)$'], a=0, e='Nhóm hạng tử.')]))

L.append(dict(id='ltc2b', chap=2, title='Luyện tập chung (Bài 9)', model='factor',
goals=['Ôn phân tích đa thức thành nhân tử.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Tính nhanh $87^2-13^2$.', a=7400, e=r'$74\cdot100$.'),
dict(t='num', q=r'Tìm $x$: $x^2-6x+9=0$.', a=3, e=r'$(x-3)^2=0$.'),
dict(t='num', q=r'Tìm $x$: $2x(x-1)-(x-1)=0$ với $x\ne1$ (số thập phân).', a=0.5, e=r'$(x-1)(2x-1)=0$.'),
dict(t='mc', q=r'$x^3-x=$', c=[r'$x(x-1)(x+1)$',r'$x(x-1)^2$',r'$x^2(x-1)$',r'$(x-1)^3$'], a=0, e='Đặt $x$ rồi hiệu hai bình phương.')]))

L.append(dict(id='btc2', chap=2, title='Bài tập cuối chương II', model='square_sum',
goals=['Tổng hợp Chương II.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Giá trị $x^3-3x^2+3x-1$ tại $x=11$?', a=1000, e=r'$(x-1)^3$.'),
dict(t='num', q=r'Giá trị nhỏ nhất của $x^2-4x+7$?', a=3, e=r'$(x-2)^2+3\ge3$.'),
dict(t='num', q=r'Tính nhanh $25^2-15^2$.', a=400, e=r'$10\cdot40$.'),
dict(t='mc', q=r'$4x^2-12x+9=$', c=[r'$(2x-3)^2$',r'$(4x-3)^2$',r'$(2x+3)^2$',r'$(2x-9)^2$'], a=0, e=r'$2\cdot2x\cdot3=12x$.'),
dict(t='num', q=r'Tìm $x$: $x^3-9x=0$ với $x>0$.', a=3, e=r'$x(x-3)(x+3)$.')]))
