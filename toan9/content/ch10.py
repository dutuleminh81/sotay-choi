# Chương X. Một số hình khối trong thực tiễn
from h import *
L = [
les('b31', 10, 'Bài 31. Hình trụ và hình nón', 'cylcone',
['Mô tả đường sinh, chiều cao, bán kính đáy của hình trụ, hình nón.', 'Tính diện tích xung quanh, thể tích của hình trụ, hình nón.'],
[p(r'Quay hình chữ nhật một vòng quanh một cạnh cố định được <b>hình trụ</b>; quay tam giác vuông một vòng quanh một cạnh góc vuông cố định được <b>hình nón</b>.'),
 box(r'<b>Hình trụ</b> bán kính đáy $r$, chiều cao $h$ (bằng độ dài đường sinh):<br>$S_{xq}=2\pi rh$; $\quad S_{tp}=2\pi rh+2\pi r^2$; $\quad V=S_{\text{đáy}}\cdot h=\pi r^2h$.'),
 box(r'<b>Hình nón</b> bán kính đáy $r$, chiều cao $h$, đường sinh $l$ với $l^2=r^2+h^2$:<br>$S_{xq}=\pi rl$; $\quad S_{tp}=\pi rl+\pi r^2$; $\quad V=\dfrac13\pi r^2h$.')],
['Dùng đường kính thay cho bán kính.', r'Dùng $h$ thay cho $l$ khi tính $S_{xq}$ hình nón.', r'Quên hệ số $\dfrac13$ của thể tích hình nón.'],
[vd(r'Hộp sữa hình trụ có $r=5$ cm, $h=12$ cm. Tính $V$ và $S_{xq}$.', r'$V=\pi\cdot25\cdot12=300\pi\approx942$ cm³; $S_{xq}=2\pi\cdot5\cdot12=120\pi\approx377$ cm².'),
 vd(r'Nón lá có $r=20$ cm, $l=25$ cm. Tính diện tích lá phủ mặt ngoài và chiều cao nón.', r'$S_{xq}=\pi\cdot20\cdot25=500\pi\approx1571$ cm²; $h=\sqrt{25^2-20^2}=15$ cm.')],
[num(r'Hình trụ $r=3$, $h=7$ có thể tích $k\pi$. $k=$', 63, r'$9\cdot7$.'), num(r'Hình nón $r=6$, $h=8$. Đường sinh $l=$', 10, r'$\sqrt{36+64}$.'),
 num(r'Hình nón $r=3$, $h=5$ có thể tích $k\pi$. $k=$', 15, r'$\dfrac13\cdot9\cdot5$.'), tf('Hình trụ có thể tích gấp ba hình nón cùng đáy, cùng chiều cao.', True, '')]),

les('b32', 10, 'Bài 32. Hình cầu', 'sphere',
['Mô tả tâm, bán kính hình cầu, mặt cầu; phần chung của mặt phẳng và hình cầu.', 'Tính diện tích mặt cầu, thể tích hình cầu.'],
[p(r'Quay nửa hình tròn một vòng quanh đường kính cố định được <b>hình cầu</b>; nửa đường tròn khi đó tạo thành <b>mặt cầu</b>.'),
 p(r'Cắt hình cầu bằng một mặt phẳng, phần chung là một <b>hình tròn</b>. Mặt phẳng đi qua tâm cắt được hình tròn lớn có bán kính $R$; cách tâm $d$ thì hình tròn có bán kính $\sqrt{R^2-d^2}$.'),
 box(r'<b>Diện tích mặt cầu:</b> $S=4\pi R^2$. $\qquad$ <b>Thể tích hình cầu:</b> $V=\dfrac43\pi R^3$.')],
['Đề cho đường kính mà thay luôn vào $R$.', r'Nhầm $4\pi R^2$ (diện tích) với $\dfrac43\pi R^3$ (thể tích).'],
[vd(r'Quả bóng có đường kính $20$ cm. Tính diện tích bề mặt và thể tích.', r'$R=10$: $S=400\pi\approx1257$ cm²; $V=\dfrac{4000}3\pi\approx4189$ cm³.'),
 vd(r'Mặt cầu có diện tích $36\pi$ cm². Tính thể tích.', r'$R^2=9\Rightarrow R=3$; $V=\dfrac43\pi\cdot27=36\pi$ cm³.')],
[num(r'Mặt cầu bán kính $5$ có diện tích $k\pi$. $k=$', 100, ''), num(r'Hình cầu bán kính $6$ có thể tích $k\pi$. $k=$', 288, r'$\dfrac43\cdot216$.'),
 num(r'Hình cầu $R=13$, mặt phẳng cách tâm $5$. Bán kính hình tròn mặt cắt?', 12, ''), tf(r'Gấp đôi bán kính thì thể tích hình cầu gấp $8$ lần.', True, r'$2^3$.')]),

les('ltc10', 10, 'Luyện tập chung (Bài 31–32)', 'cylcone', ['Ôn hình trụ, hình nón, hình cầu.'], [], [],
[vd(r'Cốc hình trụ $r=4$ cm chứa nước. Thả viên bi bán kính $3$ cm chìm hẳn, nước dâng bao nhiêu (không tràn)?', r'$V_{bi}=36\pi$; $\pi\cdot16\cdot x=36\pi\Rightarrow x=2{,}25$ cm.')],
[num(r'Hình cầu nằm khít trong hình trụ (chạm hai đáy và mặt bên). Tỉ số thể tích cầu : trụ (dạng a/b)?', 0.6667, r'$\dfrac43\pi R^3:2\pi R^3$.', 0.006), num(r'Hình trụ có $S_{xq}=60\pi$, $h=6$. $r=$', 5, ''),
 num(r'Kem gồm hình nón $r=3$, $h=10$ và nửa hình cầu $r=3$ ở trên. Tổng thể tích $k\pi$. $k=$', 48, r'$30+18$.')]),

les('btc10', 10, 'Bài tập cuối chương X', 'sphere', ['Tổng hợp Chương X.'], [], [],
[vd(r'Bồn nước gồm thân trụ $r=1$ m, dài $3$ m và hai đầu là hai nửa hình cầu bán kính $1$ m. Tính thể tích.', r'$V=\pi\cdot1\cdot3+\dfrac43\pi=\dfrac{13}3\pi\approx13{,}6$ m³.')],
[num(r'Hình nón có $S_{xq}=65\pi$, $l=13$. Chiều cao $h=$', 12, r'$r=5$.'), num(r'Hình trụ có $V=100\pi$, $r=5$. $h=$', 4, ''),
 num(r'Hình cầu có thể tích $\dfrac{32}3\pi$. $R=$', 2, r'$R^3=8$.'), mc(r'Công thức diện tích xung quanh hình nón là', [r'$2\pi rh$', r'$\pi rl$', r'$\pi rh$', r'$4\pi r^2$'], 1, '')]),
]
