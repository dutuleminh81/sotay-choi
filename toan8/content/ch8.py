# Chương VIII. Mở đầu về tính xác suất của biến cố
L = []
L.append(dict(id='b30', chap=8, title='Bài 30. Kết quả có thể và kết quả thuận lợi', model='dice',
goals=['Nhận biết các kết quả có thể của một phép thử; kết quả thuận lợi cho một biến cố.'],
theory=[
r'<p>Khi thực hiện một <b>phép thử</b> (thí nghiệm, hành động) mà kết quả không đoán trước được, tập hợp mọi kết quả có thể xảy ra gọi là <b>các kết quả có thể</b>.</p>',
r'<div class="box">Một <b>biến cố</b> $E$ liên quan tới phép thử. Một kết quả có thể làm cho $E$ xảy ra gọi là <b>kết quả thuận lợi</b> cho $E$.</div>',
r'<p>Ví dụ: gieo một con xúc xắc, có $6$ kết quả có thể $1,2,3,4,5,6$. Biến cố "số chấm chẵn" có $3$ kết quả thuận lợi: $2,4,6$.</p>'],
mistakes=['Liệt kê thiếu kết quả có thể (ví dụ gieo 2 đồng xu: quên SN khác NS).'],
examples=[
dict(q='Rút một thẻ từ hộp có 10 thẻ đánh số 1 đến 10. Liệt kê các kết quả thuận lợi cho biến cố "số rút được là số nguyên tố".', a='$2,3,5,7$ — có $4$ kết quả thuận lợi.')],
ex=[
dict(t='num', q='Gieo một con xúc xắc. Số kết quả thuận lợi cho biến cố "số chấm lớn hơn 4"?', a=2, e='$5,6$.'),
dict(t='num', q='Gieo hai đồng xu. Có bao nhiêu kết quả có thể?', a=4, e='SS, SN, NS, NN.'),
dict(t='num', q='Chọn ngẫu nhiên một số tự nhiên từ $1$ đến $20$. Số kết quả thuận lợi cho "số chia hết cho 3"?', a=6, e='$3,6,9,12,15,18$.'),
dict(t='mc', q='Gieo xúc xắc, kết quả nào KHÔNG thuận lợi cho "số chấm là số lẻ"?', c=['1','3','4','5'], a=2, e='4 là số chẵn.'),
dict(t='num', q='Một hộp có 3 bi đỏ, 5 bi xanh, 2 bi vàng (đánh số khác nhau). Lấy 1 bi, số kết quả có thể?', a=10, e='$3+5+2$.')]))

L.append(dict(id='b31', chap=8, title='Bài 31. Cách tính xác suất của biến cố bằng tỉ số', model='dice',
goals=['Tính xác suất của biến cố bằng tỉ số khi các kết quả đồng khả năng.'],
theory=[
r'<div class="box">Giả sử các kết quả có thể của phép thử là <b>đồng khả năng</b>. Khi đó xác suất của biến cố $E$: $$P(E)=\frac{\text{số kết quả thuận lợi cho }E}{\text{tổng số kết quả có thể}}.$$</div>',
r'<p>Luôn có $0\le P(E)\le1$. Biến cố chắc chắn có xác suất $1$; biến cố không thể có xác suất $0$.</p>'],
mistakes=['Áp dụng công thức khi các kết quả không đồng khả năng.', 'Đếm thiếu tổng số kết quả.'],
examples=[
dict(q='Gieo một xúc xắc cân đối. Tính xác suất được số chấm là số nguyên tố.', a=r'Thuận lợi: $2,3,5$. $P=\dfrac36=\dfrac12$.'),
dict(q='Gieo hai đồng xu cân đối. Tính xác suất hai mặt giống nhau.', a=r'SS, NN: $P=\dfrac24=\dfrac12$.')],
ex=[
dict(t='num', q='Hộp có 4 bi đỏ và 6 bi xanh. Lấy ngẫu nhiên 1 bi. Xác suất lấy bi đỏ (số thập phân)?', a=0.4, e=r'$4:10$.'),
dict(t='num', q='Gieo xúc xắc. Xác suất được số chấm chia hết cho 3 (phân số → số thập phân, 2 chữ số)?', a=0.33, tol=0.01, e=r'$\dfrac26=\dfrac13\approx0{,}33$.'),
dict(t='num', q='Chọn ngẫu nhiên 1 số từ 1 đến 50. Xác suất số đó chia hết cho 5 (số thập phân)?', a=0.2, e=r'$10:50$.'),
dict(t='mc', q='Xác suất của biến cố "gieo xúc xắc được 7 chấm" là', c=['$0$',r'$\dfrac16$',r'$\dfrac76$','$1$'], a=0, e='Biến cố không thể.'),
dict(t='num', q='Gieo hai xúc xắc. Xác suất tổng số chấm bằng 7 (số thập phân, 2 chữ số)?', a=0.17, tol=0.01, e=r'$6$ cặp trên $36$: $\dfrac16\approx0{,}17$.')]))

L.append(dict(id='b32', chap=8, title='Bài 32. Mối liên hệ giữa xác suất thực nghiệm với xác suất và ứng dụng', model='coins',
goals=['Nhận biết mối liên hệ giữa xác suất thực nghiệm và xác suất; dùng xác suất thực nghiệm để ước lượng.'],
theory=[
r'<div class="box"><b>Xác suất thực nghiệm</b> của biến cố $E$ sau $n$ lần thử: $$\frac{\text{số lần }E\text{ xảy ra}}{n}.$$ Khi $n$ càng lớn, xác suất thực nghiệm càng gần với xác suất của $E$.</div>',
r'<p><b>Ứng dụng:</b> khi không tính được xác suất bằng tỉ số, ta dùng xác suất thực nghiệm để ước lượng. Ví dụ: kiểm tra $1000$ sản phẩm thấy $12$ lỗi, ước lượng xác suất lỗi $\approx0{,}012$; trong $50\,000$ sản phẩm, ước tính có khoảng $600$ sản phẩm lỗi.</p>'],
mistakes=['Cho rằng tung đồng xu 10 lần thì phải được đúng 5 lần sấp.'],
examples=[
dict(q='Tung đồng xu 200 lần, được 108 lần sấp. Tính xác suất thực nghiệm của biến cố "sấp".', a=r'$108:200=0{,}54$, gần với $0{,}5$.')],
ex=[
dict(t='num', q='Bắn 50 phát, trúng 42 phát. Xác suất thực nghiệm bắn trúng (số thập phân)?', a=0.84, e=r'$42:50$.'),
dict(t='num', q='Một máy có xác suất thực nghiệm làm ra sản phẩm lỗi là $0{,}02$. Ước tính số sản phẩm lỗi trong 3000 sản phẩm?', a=60, e=r'$0{,}02\cdot3000$.'),
dict(t='tf', q='Gieo xúc xắc 6 lần thì chắc chắn có một lần ra mặt 6 chấm.', a=False, e='Xác suất thực nghiệm chỉ ổn định khi số lần thử lớn, không có gì chắc chắn.'),
dict(t='num', q='Trong 400 ngày quan sát có 100 ngày mưa. Ước lượng số ngày mưa trong 30 ngày?', a=7.5, e=r'$0{,}25\cdot30=7{,}5$.')]))

L.append(dict(id='ltc8', chap=8, title='Luyện tập chung (Chương VIII)', model='dice',
goals=['Ôn tính xác suất.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q='Một lớp có 18 nam, 22 nữ. Chọn ngẫu nhiên 1 bạn. Xác suất chọn được nữ (số thập phân)?', a=0.55, e=r'$22:40$.'),
dict(t='num', q='Rút 1 thẻ từ các thẻ ghi 1 đến 30. Xác suất được số chính phương (số thập phân, 2 chữ số)?', a=0.17, tol=0.01, e=r'$1,4,9,16,25$: $5/30\approx0{,}17$.'),
dict(t='num', q='Gieo hai đồng xu. Xác suất có ít nhất một mặt ngửa (số thập phân)?', a=0.75, e='3 trên 4.'),
dict(t='mc', q='Xác suất nào không thể là xác suất của một biến cố?', c=['$0$','$0{,}5$','$1$','$1{,}2$'], a=3, e='Phải nằm trong $[0;1]$.')]))

L.append(dict(id='btc8', chap=8, title='Bài tập cuối chương VIII', model='coins',
goals=['Tổng hợp Chương VIII.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q='Túi có 5 kẹo cam, 3 kẹo chanh, 2 kẹo dâu. Xác suất lấy được kẹo không phải cam (số thập phân)?', a=0.5, e=r'$5:10$.'),
dict(t='num', q='Gieo hai xúc xắc. Xác suất hai mặt có số chấm bằng nhau (số thập phân, 2 chữ số)?', a=0.17, tol=0.01, e=r'$6/36$.'),
dict(t='num', q='Một cửa hàng ghi nhận 120 trên 300 khách mua áo xanh. Nếu có 500 khách, ước tính số khách mua áo xanh?', a=200, e=r'$0{,}4\cdot500$.'),
dict(t='num', q='Chọn ngẫu nhiên số có hai chữ số. Xác suất số đó có hai chữ số giống nhau (số thập phân)?', a=0.1, e=r'$9$ số trên $90$.'),
dict(t='tf', q='Nếu các kết quả đồng khả năng và có 8 kết quả, mỗi kết quả có xác suất $\\dfrac18$.', a=True, e='Đồng khả năng.')]))
