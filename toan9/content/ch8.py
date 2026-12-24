# Chương VIII. Xác suất của biến cố trong một số mô hình xác suất đơn giản
from h import *
L = [
les('b25', 8, 'Bài 25. Phép thử ngẫu nhiên và không gian mẫu', 'twodice',
['Nhận biết phép thử ngẫu nhiên và không gian mẫu.', 'Mô tả không gian mẫu bằng liệt kê, lập bảng, vẽ sơ đồ hình cây.'],
[box(r'<b>Phép thử ngẫu nhiên</b> (phép thử) là hành động mà kết quả không thể biết trước khi thực hiện, nhưng có thể liệt kê được tất cả các kết quả có thể xảy ra.'),
 box(r'<b>Không gian mẫu</b>, kí hiệu $\Omega$, là tập hợp tất cả các kết quả có thể của phép thử.'),
 p(r'<b>Cách mô tả:</b> liệt kê các phần tử; lập bảng khi phép thử gồm hai hành động; vẽ sơ đồ hình cây khi có nhiều bước.'),
 p(r'Ví dụ: gieo hai xúc xắc, $\Omega=\{(i;j)\mid 1\le i,j\le6\}$ có $6\cdot6=36$ phần tử.')],
[r'Coi $(1;2)$ và $(2;1)$ là một kết quả khi hai xúc xắc phân biệt.', 'Lấy không trả lại mà vẫn liệt kê kết quả hai lần cùng một vật.'],
[vd(r'Tung một đồng xu hai lần. Mô tả không gian mẫu.', r'$\Omega=\{SS;SN;NS;NN\}$, có $4$ phần tử.'),
 vd(r'Hộp có $3$ thẻ số $1,2,3$. Lấy lần lượt $2$ thẻ không trả lại. Không gian mẫu có bao nhiêu phần tử?', r'$\Omega=\{(1;2),(1;3),(2;1),(2;3),(3;1),(3;2)\}$: $6$ phần tử.')],
[num(r'Gieo xúc xắc rồi tung đồng xu. Số phần tử của không gian mẫu?', 12, r'$6\cdot2$.'), num(r'Tung đồng xu $3$ lần. Số kết quả có thể?', 8, r'$2^3$.'),
 mc(r'Chọn ngẫu nhiên một chữ cái trong từ “TOAN”. Không gian mẫu là', ['$\\{T;O;A;N\\}$', '$\\{T;O\\}$', '$\\{4\\}$', '$\\{A;O\\}$'], 0, ''), tf('Trong phép thử ngẫu nhiên ta biết trước kết quả nào sẽ xảy ra.', False, 'Chỉ biết tập hợp các kết quả có thể.')]),

les('b26', 8, 'Bài 26. Xác suất của biến cố liên quan tới phép thử', 'urn',
['Nhận biết kết quả đồng khả năng.', 'Tính xác suất của biến cố bằng cách kiểm đếm số kết quả thuận lợi.'],
[box(r'Nếu các kết quả có thể của phép thử <b>đồng khả năng</b> thì xác suất của biến cố $E$ là $$P(E)=\dfrac{n(E)}{n(\Omega)},$$ trong đó $n(\Omega)$ là số kết quả có thể, $n(E)$ là số kết quả thuận lợi cho $E$.'),
 p(r'<b>Các bước:</b> 1) mô tả không gian mẫu, tính $n(\Omega)$; 2) chứng tỏ các kết quả đồng khả năng; 3) đếm $n(E)$; 4) lập tỉ số.'),
 p(r'Luôn có $0\le P(E)\le1$. Biến cố chắc chắn có xác suất $1$, biến cố không thể có xác suất $0$.')],
['Áp dụng công thức khi các kết quả không đồng khả năng (ví dụ tổng số chấm $2,3,\\dots,12$ không đồng khả năng).', 'Đếm sót kết quả thuận lợi.'],
[vd(r'Gieo đồng thời hai xúc xắc cân đối. Tính xác suất để tổng số chấm bằng $7$.', r'$n(\Omega)=36$. Thuận lợi: $(1;6),(2;5),(3;4),(4;3),(5;2),(6;1)$: $6$ kết quả. $P=\dfrac6{36}=\dfrac16$.'),
 vd(r'Hộp có $3$ bi đỏ, $5$ bi xanh cùng kích thước. Lấy ngẫu nhiên một viên. Tính xác suất lấy được bi đỏ.', r'$P=\dfrac38$.')],
[num(r'Gieo một xúc xắc. Xác suất được số chấm chẵn?', 0.5, r'$\dfrac36$.'), num(r'Chọn ngẫu nhiên một số từ $1$ đến $20$. Xác suất chọn được số chia hết cho $5$?', 0.2, r'$\dfrac4{20}$.'),
 mc(r'Tung đồng xu hai lần. Xác suất có đúng một mặt ngửa là', [r'$\dfrac14$', r'$\dfrac12$', r'$\dfrac34$', '$1$'], 1, r'$SN,NS$.'), tf(r'Xác suất của một biến cố có thể bằng $1{,}2$.', False, r'$0\le P\le1$.')]),

les('ltc8', 8, 'Luyện tập chung (Bài 25–26)', 'twodice', ['Ôn không gian mẫu, xác suất.'], [], [],
[vd(r'Hai túi: túi I có thẻ $1,2,3$; túi II có thẻ $4,5$. Rút mỗi túi một thẻ. Xác suất để tổng là số chẵn?', r'$n(\Omega)=6$. Thuận lợi: $(1;5),(2;4),(3;5)$. $P=\dfrac36=\dfrac12$.')],
[num(r'Gieo hai xúc xắc. Số kết quả để hai mặt giống nhau?', 6, ''), num(r'Lớp có $18$ nam, $22$ nữ. Chọn ngẫu nhiên một bạn. Xác suất chọn được bạn nam?', 0.45, r'$\dfrac{18}{40}$.'),
 num(r'Gia đình có hai con, khả năng sinh trai, gái như nhau. Xác suất có cả trai và gái?', 0.5, r'$TG, GT$.')]),

les('btc8', 8, 'Bài tập cuối chương VIII', 'urn', ['Tổng hợp Chương VIII.'], [], [],
[vd(r'Gieo hai xúc xắc. Tính xác suất có ít nhất một mặt $6$ chấm.', r'Số kết quả không có mặt $6$: $5\cdot5=25$. Thuận lợi $36-25=11$. $P=\dfrac{11}{36}$.')],
[num(r'Có $4$ thẻ $1,2,3,4$. Rút lần lượt hai thẻ không trả lại. $n(\Omega)=$', 12, r'$4\cdot3$.'), num(r'Tung đồng xu $3$ lần. Xác suất cả ba lần đều ngửa?', 0.125, r'$\dfrac18$.'),
 num(r'Hộp có $n$ bi, trong đó $6$ bi vàng, xác suất lấy được bi vàng là $0{,}3$. $n=$', 20, r'$6:0{,}3$.')]),
]
