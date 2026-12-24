# Chương VII. Tần số và tần số tương đối
from h import *
T1 = '<table class="tbl"><tr><th>Điểm</th><td>6</td><td>7</td><td>8</td><td>9</td><td>10</td></tr><tr><th>Tần số</th><td>5</td><td>8</td><td>12</td><td>10</td><td>5</td></tr></table>'
T2 = '<table class="tbl"><tr><th>Chiều cao (cm)</th><td>[150;155)</td><td>[155;160)</td><td>[160;165)</td><td>[165;170)</td></tr><tr><th>Tần số</th><td>6</td><td>14</td><td>12</td><td>8</td></tr></table>'
L = [
les('b22', 7, 'Bài 22. Bảng tần số và biểu đồ tần số', 'freqbars',
['Nhận biết tần số, lập bảng tần số.', 'Vẽ và đọc biểu đồ tần số dạng cột, dạng đoạn thẳng.'],
[box(r'Số lần xuất hiện của một giá trị trong mẫu dữ liệu gọi là <b>tần số</b> của giá trị đó. <b>Bảng tần số</b> là bảng thống kê cho biết tần số của các giá trị.'),
 p('Ví dụ, điểm kiểm tra của $40$ học sinh:') + T1,
 p(r'Tổng các tần số bằng <b>cỡ mẫu</b> $N$: ở bảng trên $N=5+8+12+10+5=40$.'),
 box(r'<b>Biểu đồ tần số</b> biểu diễn các giá trị và tần số tương ứng, dạng <b>cột</b> hoặc dạng <b>đoạn thẳng</b>: trục ngang ghi các giá trị, trục đứng ghi tần số.')],
['Nhầm giá trị với tần số.', 'Đếm sót hoặc đếm trùng: hãy kiểm tra tổng các tần số bằng $N$.'],
[vd(r'Số anh chị em của $10$ bạn: $0;1;1;2;1;0;3;1;2;1$. Lập bảng tần số.', r'Giá trị $0$: $2$ lần; $1$: $5$ lần; $2$: $2$ lần; $3$: $1$ lần. Tổng $10$.')],
[num(r'Dãy $5;7;7;8;5;7;9$. Tần số của giá trị $7$?', 3, ''), num(r'Theo bảng điểm trong bài (điểm $6$ đến $10$ có tần số $5;8;12;10;5$), có bao nhiêu học sinh đạt từ $9$ điểm?', 15, r'$10+5$.'),
 tf('Tổng các tần số trong bảng tần số bằng cỡ mẫu.', True, ''), mc('Trên biểu đồ tần số dạng cột, chiều cao mỗi cột cho biết', ['giá trị của dữ liệu', 'tần số của giá trị', 'cỡ mẫu', 'số giá trị khác nhau'], 1, '')]),

les('b23', 7, 'Bài 23. Bảng tần số tương đối và biểu đồ tần số tương đối', 'relfreq',
['Nhận biết, tính tần số tương đối; lập bảng tần số tương đối.', 'Vẽ và đọc biểu đồ tần số tương đối dạng cột, dạng hình quạt tròn.'],
[box(r'<b>Tần số tương đối</b> của giá trị $x_i$ có tần số $m_i$ trong mẫu cỡ $N$: $$f_i=\dfrac{m_i}{N}\cdot100\%.$$'),
 p(r'Tổng các tần số tương đối bằng $100\%$. Tần số tương đối là ước lượng cho xác suất xuất hiện giá trị đó.'),
 box(r'<b>Biểu đồ hình quạt tròn:</b> hình quạt biểu diễn tần số tương đối $f\%$ có số đo cung (góc ở tâm) bằng $f\%\cdot360^\circ=3{,}6^\circ\cdot f$.')],
['Chia cho số giá trị khác nhau thay vì chia cho $N$.', r'Làm tròn khiến tổng khác $100\%$ mà không kiểm tra lại.'],
[vd(r'Trong $40$ học sinh có $14$ bạn đi xe đạp. Tính tần số tương đối và góc ở tâm tương ứng.', r'$f=\dfrac{14}{40}\cdot100\%=35\%$; góc $=3{,}6^\circ\cdot35=126^\circ$.')],
[num(r'Giá trị có tần số $9$ trong mẫu cỡ $60$. Tần số tương đối (%)?', 15, r'$\dfrac9{60}$.'), num(r'Hình quạt ứng với $20\%$ có góc ở tâm bao nhiêu độ?', 72, r'$3{,}6\cdot20$.'),
 num(r'Tần số tương đối $25\%$, cỡ mẫu $80$. Tần số?', 20, ''), tf(r'Tổng các tần số tương đối bằng $360\%$.', False, r'Bằng $100\%$.')]),

les('ltc7', 7, 'Luyện tập chung (Bài 22–23)', 'freqbars', ['Ôn tần số, tần số tương đối.'], [], [],
[vd(r'Gieo xúc xắc $50$ lần, mặt $6$ xuất hiện $9$ lần. Tính tần số tương đối của mặt $6$.', r'$\dfrac9{50}\cdot100\%=18\%$.')],
[num(r'Bảng tần số có các tần số $4;6;x;5$ và $N=25$. $x=$', 10, ''), num(r'Các tần số tương đối là $30\%;25\%;x\%;15\%$. $x=$', 30, r'$100-70$.'),
 num(r'Hình quạt có góc ở tâm $90^\circ$ ứng với tần số tương đối bao nhiêu %?', 25, '')]),

les('b24', 7, 'Bài 24. Bảng tần số, tần số tương đối ghép nhóm và biểu đồ', 'histo',
['Lập bảng tần số ghép nhóm, bảng tần số tương đối ghép nhóm.', 'Vẽ biểu đồ tần số tương đối ghép nhóm dạng cột, dạng đoạn thẳng.'],
[box(r'Khi dữ liệu có nhiều giá trị khác nhau, ta ghép thành các <b>nhóm</b> dạng $[a;b)$ gồm các giá trị $x$ với $a\le x<b$; $b-a$ là độ dài nhóm. <b>Tần số của nhóm</b> là số giá trị thuộc nhóm đó.'),
 p('Ví dụ chiều cao của $40$ học sinh:') + T2,
 box(r'<b>Tần số tương đối của nhóm:</b> $f=\dfrac{m}{N}\cdot100\%$. Trong ví dụ, nhóm $[155;160)$ có $f=\dfrac{14}{40}\cdot100\%=35\%$.'),
 p(r'<b>Biểu đồ dạng cột:</b> các cột kề nhau, mỗi cột ứng với một nhóm. <b>Dạng đoạn thẳng:</b> nối các điểm có hoành độ là <b>trung điểm</b> $\dfrac{a+b}2$ của nhóm, tung độ là tần số tương đối.')],
[r'Xếp giá trị $155$ vào nhóm $[150;155)$ (sai: thuộc nhóm $[155;160)$).', 'Vẽ các cột ghép nhóm rời nhau.'],
[vd(r'Dùng bảng trên, tính tần số tương đối của nhóm $[165;170)$ và giá trị đại diện của nhóm.', r'$f=\dfrac8{40}\cdot100\%=20\%$; giá trị đại diện $\dfrac{165+170}2=167{,}5$ cm.')],
[num(r'Nhóm $[20;30)$ có $12$ giá trị trong mẫu $48$. Tần số tương đối (%)?', 25, ''), num(r'Giá trị đại diện của nhóm $[40;50)$?', 45, ''),
 mc(r'Giá trị $160$ thuộc nhóm nào?', ['$[150;155)$', '$[155;160)$', '$[160;165)$', '$[165;170)$'], 2, r'$160\le x<165$.'), tf(r'Nhóm $[a;b)$ chứa giá trị $b$.', False, r'$x<b$.')]),

les('btc7', 7, 'Bài tập cuối chương VII', 'histo', ['Tổng hợp Chương VII.'], [], [],
[vd(r'Thời gian đi học (phút) của $50$ bạn: $[0;10)$: $15$; $[10;20)$: $25$; $[20;30)$: $10$. Tỉ lệ bạn đi dưới $20$ phút?', r'$\dfrac{15+25}{50}=80\%$.')],
[num(r'Cỡ mẫu $N=200$, một nhóm có tần số tương đối $18\%$. Tần số nhóm đó?', 36, ''), num(r'Các nhóm có tần số $7;11;x;9$, tổng $40$. $x=$', 13, ''),
 mc('Biểu đồ thích hợp nhất để thể hiện tỉ lệ từng phần so với toàn thể là', ['biểu đồ hình quạt tròn', 'biểu đồ đoạn thẳng', 'biểu đồ tranh', 'bảng số liệu gốc'], 0, '')]),
]
