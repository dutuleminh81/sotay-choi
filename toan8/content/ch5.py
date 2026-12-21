# Chương V. Dữ liệu và biểu đồ
L = []
L.append(dict(id='b18', chap=5, title='Bài 18. Thu thập và phân loại dữ liệu', model='databars',
goals=['Thu thập dữ liệu bằng quan sát, phỏng vấn, lập phiếu hỏi, từ nguồn có sẵn.', 'Phân loại dữ liệu; nhận ra dữ liệu không hợp lí.'],
theory=[
r'<p><b>Cách thu thập dữ liệu:</b> <i>trực tiếp</i> (quan sát, làm thí nghiệm, lập phiếu hỏi, phỏng vấn) hoặc <i>gián tiếp</i> (từ sách báo, internet, cơ quan thống kê...).</p>',
r'<div class="box"><b>Phân loại dữ liệu:</b><br>• <b>Dữ liệu định tính</b> (không là số): màu sắc, môn học yêu thích, xếp loại "Tốt/Khá/Đạt"...<br>• <b>Dữ liệu định lượng</b> (là số): chiều cao, điểm số, số anh chị em...<br>Dữ liệu định lượng gồm <i>rời rạc</i> (đếm được: số học sinh) và <i>liên tục</i> (đo được: chiều cao, cân nặng).</div>',
r'<p><b>Tính hợp lí của dữ liệu:</b> dữ liệu phải đúng định dạng, nằm trong phạm vi có thể (ví dụ điểm từ $0$ đến $10$, tuổi học sinh lớp 8 không thể là $45$), và tính <b>đại diện</b> của mẫu khảo sát.</p>'],
mistakes=['Coi dữ liệu dạng số thứ tự (số áo, mã số) là định lượng — thực ra đó là định tính.', 'Khảo sát một nhóm nhỏ không đại diện rồi kết luận cho cả trường.'],
examples=[
dict(q='Dữ liệu "nơi sinh của học sinh lớp 8A" thuộc loại nào?', a='Định tính (không phải số).'),
dict(q='Bạn An hỏi 5 bạn trong đội bóng đá để kết luận "học sinh cả trường thích bóng đá nhất". Kết luận có hợp lí không?', a='Không: mẫu quá nhỏ và không đại diện (chỉ hỏi người trong đội bóng).')],
ex=[
dict(t='mc', q='Dữ liệu nào là định lượng?', c=['Màu áo yêu thích','Cân nặng (kg)','Tên môn học','Xếp loại học lực'], a=1, e='Cân nặng là số đo được.'),
dict(t='mc', q='"Số học sinh vắng mỗi ngày" là dữ liệu', c=['định tính','định lượng rời rạc','định lượng liên tục','không phải dữ liệu'], a=1, e='Đếm được, là số nguyên.'),
dict(t='tf', q='Chiều cao của học sinh là dữ liệu định lượng liên tục.', a=True, e='Đo được, có thể lấy mọi giá trị trong một khoảng.'),
dict(t='mc', q='Trong bảng điểm môn Toán, giá trị nào KHÔNG hợp lí?', c=['$7{,}5$','$10$','$0$','$11$'], a=3, e='Thang điểm 10.'),
dict(t='mc', q='Cách nào là thu thập dữ liệu gián tiếp?', c=['Phỏng vấn bạn bè','Đo chiều cao các bạn','Lấy số liệu dân số từ Tổng cục Thống kê','Làm thí nghiệm gieo xúc xắc'], a=2, e='Lấy từ nguồn có sẵn.')]))

L.append(dict(id='b19', chap=5, title='Bài 19. Biểu diễn dữ liệu bằng bảng, biểu đồ', model='databars',
goals=['Lựa chọn và biểu diễn dữ liệu bằng bảng, biểu đồ cột, cột kép, đoạn thẳng, hình quạt tròn.', 'Chuyển dữ liệu giữa các dạng biểu diễn.'],
theory=[
r'<p><b>Bảng thống kê</b> và các loại biểu đồ: <b>tranh</b>, <b>cột</b>, <b>cột kép</b> (so sánh hai bộ dữ liệu), <b>đoạn thẳng</b> (biểu diễn sự thay đổi theo thời gian), <b>hình quạt tròn</b> (biểu diễn tỉ lệ các phần trong tổng thể).</p>',
r'<div class="box"><b>Biểu đồ hình quạt tròn:</b> phần chiếm $p\%$ ứng với hình quạt có góc ở tâm $$\alpha=p\%\cdot360^\circ.$$ Tổng các phần bằng $100\%$.</div>',
r'<p><b>Chọn biểu đồ:</b> so sánh số lượng → cột; theo thời gian → đoạn thẳng; tỉ lệ phần trăm của tổng thể → quạt tròn.</p>'],
mistakes=['Dùng biểu đồ quạt cho dữ liệu không phải các phần của một tổng thể.', 'Trục dọc biểu đồ cột không bắt đầu từ $0$ làm sai lệch so sánh.'],
examples=[
dict(q=r'Lớp có $40$ HS, $10$ HS thích Toán. Hình quạt "thích Toán" có góc ở tâm bao nhiêu?', a=r'$10:40=25\%$; $25\%\cdot360^\circ=90^\circ$.')],
ex=[
dict(t='num', q=r'Một phần chiếm $30\%$ tổng thể. Góc ở tâm của hình quạt tương ứng (độ)?', a=108, e=r'$0{,}3\cdot360=108$.'),
dict(t='num', q=r'Hình quạt có góc ở tâm $72^\circ$ chiếm bao nhiêu phần trăm?', a=20, e=r'$72:360=0{,}2$.'),
dict(t='mc', q='Để biểu diễn nhiệt độ trung bình 12 tháng trong năm nên dùng', c=['biểu đồ quạt','biểu đồ đoạn thẳng','biểu đồ tranh','bảng chữ'], a=1, e='Theo thời gian → đoạn thẳng.'),
dict(t='mc', q='Để so sánh điểm trung bình của nam và nữ ở 4 môn học nên dùng', c=['biểu đồ cột kép','biểu đồ quạt','biểu đồ tranh','biểu đồ đoạn thẳng'], a=0, e='Hai bộ dữ liệu cùng danh mục.'),
dict(t='num', q=r'Biểu đồ quạt có ba phần $45\%$, $35\%$ và $x\%$. Tìm $x$.', a=20, e=r'$100-45-35=20$.')]))

L.append(dict(id='b20', chap=5, title='Bài 20. Phân tích số liệu thống kê dựa vào biểu đồ', model='databars',
goals=['Phát hiện vấn đề, quy luật đơn giản từ biểu đồ.', 'Nhận biết biểu đồ gây hiểu lầm.'],
theory=[
r'<p>Khi đọc biểu đồ, cần xác định: đối tượng thống kê, tiêu chí, đơn vị; giá trị lớn nhất, nhỏ nhất; xu hướng tăng/giảm; so sánh các nhóm.</p>',
r'<div class="box"><b>Mức tăng/giảm phần trăm</b> từ $a$ lên $b$: $$\frac{b-a}{a}\cdot100\%.$$</div>',
r'<p><b>Biểu đồ gây hiểu lầm:</b> trục không bắt đầu từ $0$, khoảng chia không đều, hình 3D làm méo tỉ lệ, tổng phần trăm khác $100\%$.</p>'],
mistakes=[r'Tính phần trăm tăng bằng $\dfrac{b-a}{b}$ (chia nhầm cho giá trị sau).'],
examples=[
dict(q=r'Doanh thu năm 2023 là $80$ triệu, năm 2024 là $100$ triệu. Tăng bao nhiêu phần trăm?', a=r'$\dfrac{100-80}{80}=25\%$.')],
ex=[
dict(t='num', q=r'Số sách thư viện tăng từ $500$ lên $650$ cuốn. Tăng bao nhiêu phần trăm?', a=30, e=r'$150:500=30\%$.'),
dict(t='num', q=r'Lượng mưa giảm từ $200$ mm xuống $150$ mm. Giảm bao nhiêu phần trăm?', a=25, e=r'$50:200=25\%$.'),
dict(t='tf', q='Biểu đồ cột có trục dọc bắt đầu từ 90 có thể làm chênh lệch trông lớn hơn thực tế.', a=True, e='Cắt trục phóng đại khác biệt.'),
dict(t='mc', q='Biểu đồ quạt có các phần $40\%, 35\%, 30\%$. Nhận xét đúng là', c=['Hợp lí','Sai vì tổng vượt $100\%$','Sai vì phải có 4 phần','Sai vì $40\%$ quá lớn'], a=1, e=r'Tổng $105\%$.')]))

L.append(dict(id='ltc5', chap=5, title='Luyện tập chung (Chương V)', model='databars',
goals=['Ôn thu thập, biểu diễn, phân tích dữ liệu.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Lớp 40 HS, $15\%$ đi xe đạp. Số HS đi xe đạp?', a=6, e=r'$0{,}15\cdot40=6$.'),
dict(t='num', q=r'Một nhóm chiếm $54^\circ$ trên biểu đồ quạt của $200$ người. Nhóm có bao nhiêu người?', a=30, e=r'$54:360=15\%$, $15\%\cdot200=30$.'),
dict(t='mc', q='"Thời gian tự học mỗi ngày (phút)" là dữ liệu', c=['định tính','định lượng'], a=1, e='Là số.'),
dict(t='tf', q='Biểu đồ đoạn thẳng thích hợp để biểu diễn tỉ lệ các phần của tổng thể.', a=False, e='Nên dùng biểu đồ quạt.')]))

L.append(dict(id='btc5', chap=5, title='Bài tập cuối chương V', model='databars',
goals=['Tổng hợp Chương V.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Giá vé tăng từ $40$ nghìn lên $46$ nghìn. Tăng bao nhiêu phần trăm?', a=15, e=r'$6:40=15\%$.'),
dict(t='num', q=r'Hình quạt chiếm $12{,}5\%$. Góc ở tâm (độ)?', a=45, e=r'$0{,}125\cdot360=45$.'),
dict(t='mc', q='Dữ liệu nào là định tính?', c=['Số điện thoại di động trong gia đình','Loại phương tiện đến trường','Quãng đường từ nhà đến trường','Nhiệt độ cơ thể'], a=1, e='Không phải số.'),
dict(t='mc', q='Khảo sát món ăn yêu thích của HS toàn trường, mẫu nào đại diện nhất?', c=['10 HS lớp 8A','Mỗi lớp chọn ngẫu nhiên 5 HS','Các HS trong căng tin lúc 10h','Đội tuyển Toán'], a=1, e='Trải đều các lớp và ngẫu nhiên.'),
dict(t='num', q=r'Tỉ lệ HS đạt tốt: lớp A $12/30$, lớp B $15/40$. Tỉ lệ của lớp cao hơn là bao nhiêu phần trăm?', a=40, e=r'A: $40\%$; B: $37{,}5\%$.')]))
