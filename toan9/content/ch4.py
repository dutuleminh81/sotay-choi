# Chương IV. Hệ thức lượng trong tam giác vuông
from h import *
L = [
les('b11', 4, 'Bài 11. Tỉ số lượng giác của góc nhọn', 'trig',
['Nhận biết sin, côsin, tang, côtang của góc nhọn.', r'Giải thích tỉ số lượng giác của $30^\circ,45^\circ,60^\circ$ và của hai góc phụ nhau.', 'Tính tỉ số lượng giác bằng máy tính cầm tay.'],
[box(r'Xét tam giác $ABC$ vuông tại $A$, $\widehat B=\alpha$: $$\sin\alpha=\dfrac{\text{đối}}{\text{huyền}}=\dfrac{AC}{BC},\quad\cos\alpha=\dfrac{\text{kề}}{\text{huyền}}=\dfrac{AB}{BC},$$ $$\tan\alpha=\dfrac{\text{đối}}{\text{kề}}=\dfrac{AC}{AB},\quad\cot\alpha=\dfrac{\text{kề}}{\text{đối}}=\dfrac{AB}{AC}.$$'),
 p(r'Với góc nhọn $\alpha$: $0<\sin\alpha<1$, $0<\cos\alpha<1$, $\cot\alpha=\dfrac1{\tan\alpha}$.'),
 '<table class="tbl"><tr><th></th><th>$30^\\circ$</th><th>$45^\\circ$</th><th>$60^\\circ$</th></tr><tr><td>$\\sin$</td><td>$\\frac12$</td><td>$\\frac{\\sqrt2}2$</td><td>$\\frac{\\sqrt3}2$</td></tr><tr><td>$\\cos$</td><td>$\\frac{\\sqrt3}2$</td><td>$\\frac{\\sqrt2}2$</td><td>$\\frac12$</td></tr><tr><td>$\\tan$</td><td>$\\frac{\\sqrt3}3$</td><td>$1$</td><td>$\\sqrt3$</td></tr><tr><td>$\\cot$</td><td>$\\sqrt3$</td><td>$1$</td><td>$\\frac{\\sqrt3}3$</td></tr></table>',
 box(r'<b>Hai góc phụ nhau:</b> sin góc này bằng côsin góc kia, tang góc này bằng côtang góc kia: $\sin\alpha=\cos(90^\circ-\alpha)$, $\tan\alpha=\cot(90^\circ-\alpha)$.')],
['Nhầm cạnh đối và cạnh kề khi đổi sang góc nhọn còn lại.', r'Để máy tính ở chế độ khác độ (phải là $\text{DEG}$).'],
[vd(r'Tam giác $ABC$ vuông tại $A$, $AB=3$, $AC=4$. Tính các tỉ số lượng giác của góc $B$.', r'$BC=5$; $\sin B=\dfrac45$, $\cos B=\dfrac35$, $\tan B=\dfrac43$, $\cot B=\dfrac34$.'),
 vd(r'Viết $\sin65^\circ$ thành tỉ số lượng giác của góc nhỏ hơn $45^\circ$.', r'$\sin65^\circ=\cos25^\circ$.')],
[num(r'Tam giác vuông có cạnh đối góc $\alpha$ bằng $6$, cạnh huyền $10$. $\sin\alpha=$', 0.6, ''), num(r'Tính $\tan45^\circ+2\sin30^\circ$.', 2, r'$1+1$.'),
 mc(r'$\cos40^\circ$ bằng', [r'$\sin40^\circ$', r'$\sin50^\circ$', r'$\tan50^\circ$', r'$\cos50^\circ$'], 1, r'Hai góc phụ nhau.'),
 tf(r'$\sin\alpha$ của góc nhọn luôn nhỏ hơn $1$.', True, 'Cạnh góc vuông nhỏ hơn cạnh huyền.')]),

les('b12', 4, 'Bài 12. Một số hệ thức giữa cạnh, góc trong tam giác vuông và ứng dụng', 'tower',
['Giải thích các hệ thức giữa cạnh và góc trong tam giác vuông.', 'Giải tam giác vuông; đo gián tiếp chiều cao, khoảng cách.'],
[box(r'Trong tam giác vuông, mỗi cạnh góc vuông bằng:<br>• cạnh huyền nhân với <b>sin góc đối</b> hoặc nhân với <b>côsin góc kề</b>;<br>• cạnh góc vuông kia nhân với <b>tang góc đối</b> hoặc nhân với <b>côtang góc kề</b>.'),
 p(r'Tam giác $ABC$ vuông tại $A$, $BC=a$, $CA=b$, $AB=c$: $$b=a\sin B=a\cos C=c\tan B=c\cot C.$$'),
 p(r'<b>Giải tam giác vuông</b> là tìm các cạnh và góc còn lại khi biết hai cạnh, hoặc một cạnh và một góc nhọn.')],
[r'Dùng $\sin$ khi đề cho hai cạnh góc vuông (phải dùng $\tan$).', 'Quên cộng chiều cao của giác kế hoặc tầm mắt.'],
[vd(r'Thang dài $4$ m tạo với mặt đất góc $60^\circ$. Đầu thang cao bao nhiêu?', r'$h=4\sin60^\circ=2\sqrt3\approx3{,}46$ m.'),
 vd(r'Đứng cách chân tháp $50$ m, nhìn đỉnh tháp với góc nâng $40^\circ$, mắt cao $1{,}6$ m. Tính chiều cao tháp (làm tròn đến hàng phần mười).', r'$h=50\tan40^\circ+1{,}6\approx43{,}6$ m.')],
[num(r'Tam giác vuông có cạnh huyền $10$ cm, góc nhọn $30^\circ$. Cạnh đối góc đó dài (cm)?', 5, r'$10\sin30^\circ$.'),
 num(r'Cột đèn có bóng dài $7$ m khi tia nắng tạo với mặt đất góc $45^\circ$. Cột cao (m)?', 7, r'$7\tan45^\circ$.'),
 mc(r'Tam giác $ABC$ vuông tại $A$. Hệ thức đúng là', [r'$AB=BC\sin B$', r'$AB=BC\cos B$', r'$AB=AC\tan B$', r'$AB=BC\tan C$'], 1, r'$AB$ kề góc $B$.'),
 tf(r'Trong tam giác vuông, cạnh góc vuông bằng cạnh huyền nhân côsin góc đối.', False, 'Nhân sin góc đối hoặc côsin góc kề.')]),

les('ltc4', 4, 'Luyện tập chung (Bài 11–12)', 'trig', ['Ôn tỉ số lượng giác, giải tam giác vuông.'], [], [],
[vd(r'Giải tam giác $ABC$ vuông tại $A$ có $BC=8$, $\widehat C=30^\circ$.', r'$\widehat B=60^\circ$; $AB=8\sin30^\circ=4$; $AC=8\cos30^\circ=4\sqrt3$.')],
[num(r'Tam giác vuông có hai cạnh góc vuông $5$ và $12$. Sin của góc nhỏ nhất (dạng phân số a/b)?', 0.3846, r'$\dfrac5{13}$.', 0.006), num(r'Tính $\sin^230^\circ+\cos^230^\circ$.', 1, r'$\dfrac14+\dfrac34$.'),
 num(r'Tính $\dfrac{\sin20^\circ}{\cos70^\circ}$.', 1, r'$20^\circ+70^\circ=90^\circ$.'), tf(r'$\tan25^\circ\cdot\tan65^\circ=1$.', True, r'$\tan65^\circ=\cot25^\circ$.')]),

les('btc4', 4, 'Bài tập cuối chương IV', 'tower', ['Tổng hợp Chương IV.'], [], [],
[vd(r'Từ đỉnh hải đăng cao $60$ m nhìn một con thuyền với góc hạ $30^\circ$. Thuyền cách chân hải đăng bao xa?', r'$d=\dfrac{60}{\tan30^\circ}=60\sqrt3\approx104$ m.')],
[num(r'Tam giác $ABC$ vuông tại $A$, $AB=6$, $\tan B=\dfrac43$. Tính $AC$.', 8, r'$6\cdot\dfrac43$.'), num(r'Dốc dài $100$ m, nghiêng $30^\circ$. Đỉnh dốc cao (m)?', 50, r'$100\sin30^\circ$.'),
 num(r'Hình chữ nhật có đường chéo $12$, tạo với cạnh dài góc $30^\circ$. Chiều rộng?', 6, r'$12\sin30^\circ$.'), mc(r'Cho $\sin\alpha=\dfrac{\sqrt3}2$ với $\alpha$ nhọn. $\alpha=$', [r'$30^\circ$', r'$45^\circ$', r'$60^\circ$', r'$75^\circ$'], 2, '')]),
]
