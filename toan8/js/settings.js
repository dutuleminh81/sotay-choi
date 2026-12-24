/* Tùy chỉnh giao diện + thông tin tác giả, phiên bản */
(function(){
'use strict';
var VER={v:'1.3.0',d:'24/12/2026',author:'GV. Lê Minh Du Tử',
  log:[['1.3.0','24/12/2026','39 video lý thuyết có giọng đọc tiếng Việt, lời đọc khớp với hình'],
       ['1.2.0','24/12/2026','Gia sư AI dùng Google Gemini (tự nhập khóa API trong Tùy chỉnh, khóa chỉ lưu trên máy)'],
       ['1.1.1','24/12/2026','Sách 3D: giữ chuột phải và kéo để di chuyển khung cảnh; sửa lỗi chữ tiếng Việt bị tách dấu trên trang sách'],
       ['1.1.0','24/12/2026','Tùy chỉnh giao diện, gia sư cho từng bài, tên tác giả và số phiên bản'],
       ['1.0.3','23/12/2026','Đồ thị động trong Sách 3D'],
       ['1.0.2','23/12/2026','Sách 3D: lật trang, mô hình nổi trên trang sách'],
       ['1.0.1','22/12/2026','Thêm dạng câu hỏi vận dụng'],
       ['1.0.0','22/12/2026','100 câu mỗi bài, video lý thuyết, mô hình 3D cho mọi bài']]};
if(window.THT)VER=THT.ver; // chạy trong app ghép Tự học Toán
window.T8VER=VER;
var KEY=window.THT?THT.settingsKey:'toan8.v2.settings';
var DEF={theme:'light',fs:'md',ff:'sans',accent:'blue',width:'normal',motion:'full',q3d:'high',tutor:'on'};
var OPT={
  theme:{t:'Chủ đề màu',o:[['light','Sáng'],['paper','Giấy ngà'],['dark','Tối'],['contrast','Tương phản cao']]},
  fs:{t:'Cỡ chữ',o:[['sm','Nhỏ'],['md','Vừa'],['lg','Lớn'],['xl','Rất lớn']]},
  ff:{t:'Phông chữ',o:[['sans','Không chân'],['serif','Có chân (như sách)'],['wide','Dễ đọc (rộng)']]},
  accent:{t:'Màu nhấn',o:[['blue','Xanh dương'],['green','Xanh lá'],['orange','Cam'],['purple','Tím'],['red','Đỏ']]},
  width:{t:'Độ rộng nội dung',o:[['normal','Vừa'],['wide','Rộng'],['full','Toàn màn hình']]},
  motion:{t:'Hiệu ứng chuyển động',o:[['full','Đầy đủ'],['reduce','Giảm bớt']]},
  q3d:{t:'Chất lượng đồ họa 3D',o:[['high','Cao (có bóng đổ)'],['low','Nhẹ (máy yếu)']]},
  tutor:{t:'Nút Gia sư trong bài',o:[['on','Hiện'],['off','Ẩn']]}
};
var ACC={blue:'#2c6bed',green:'#16855b',orange:'#d4691a',purple:'#7a3cc7',red:'#c8372d'};
var cur=load();
function load(){var s={};try{s=JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){}var o={};for(var k in DEF)o[k]=(s[k]&&OPT[k].o.some(function(x){return x[0]===s[k];}))?s[k]:DEF[k];return o;}
function save(){try{localStorage.setItem(KEY,JSON.stringify(cur));}catch(e){}}
function apply(){
  var h=document.documentElement;
  ['theme','fs','ff','width','motion'].forEach(function(k){h.setAttribute('data-'+k,cur[k]);});
  h.style.setProperty('--pri',cur.theme==='contrast'?'#0033cc':ACC[cur.accent]);
  try{document.dispatchEvent(new CustomEvent('t8settings',{detail:cur}));}catch(e){}
}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function open(){
  close();
  var d=document.createElement('div');d.id='t8set';d.setAttribute('role','dialog');d.setAttribute('aria-label','Tùy chỉnh');
  var h='<div class="ts-box"><div class="ts-h"><b>⚙ Tùy chỉnh giao diện</b><button class="ts-x" aria-label="Đóng">✕</button></div><div class="ts-b">';
  Object.keys(OPT).forEach(function(k){h+='<div class="ts-row"><div class="ts-l">'+OPT[k].t+'</div><div class="ts-o">'+OPT[k].o.map(function(x){
    var sw=k==='accent'?'<i style="background:'+ACC[x[0]]+'"></i>':'';
    return '<button data-k="'+k+'" data-v="'+x[0]+'" class="'+(cur[k]===x[0]?'on':'')+'">'+sw+esc(x[1])+'</button>';}).join('')+'</div></div>';});
  if(window.T8AI)h+=T8AI.settingsHTML();
  h+='<div class="ts-row"><button class="ts-reset">↺ Khôi phục mặc định</button></div>';
  h+='<div class="ts-about"><b>Giới thiệu</b><p>'+(window.THT?'Tự học Toán (lớp 8, lớp 9)':'Tự học Toán 8')+' – Kết nối tri thức<br>Tác giả: <b>'+esc(VER.author)+'</b><br>Phiên bản <b>'+VER.v+'</b> ('+VER.d+')</p><details><summary>Các lần cập nhật</summary><ul>'+VER.log.map(function(x){return '<li><b>'+x[0]+'</b> ('+x[1]+'): '+esc(x[2])+'</li>';}).join('')+'</ul></details></div>';
  h+='</div></div>';
  d.innerHTML=h;document.body.appendChild(d);
  d.addEventListener('click',function(e){
    if(e.target===d||e.target.closest('.ts-x')){close();return;}
    var b=e.target.closest('button[data-k]');
    if(b){cur[b.dataset.k]=b.dataset.v;save();apply();d.querySelectorAll('button[data-k="'+b.dataset.k+'"]').forEach(function(x){x.classList.toggle('on',x===b);});return;}
    if(e.target.closest('.ts-reset')){cur=Object.assign({},DEF);save();apply();open();}
  });
  if(window.T8AI)T8AI.bind(d);
  d.querySelector('.ts-x').focus();
}
function close(){var d=document.getElementById('t8set');if(d)d.remove();}
document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
window.T8SET={get:function(k){return cur[k];},open:open,close:close,apply:apply,reload:function(){cur=load();apply();}};
apply();
})();
