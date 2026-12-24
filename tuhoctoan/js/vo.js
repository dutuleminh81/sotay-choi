/* Vỏ của app "Tự học Toán": chọn lớp, rồi nạp đúng phần của lớp đó.
   Địa chỉ: ?lop=8#/bai/b5. Không có ?lop thì hiện trang chọn lớp.
   Mỗi lần chỉ nạp một lớp, vì mã của hai lớp dùng chung tên biến toàn cục. */
(function(){
'use strict';
var LOP={
  8:{ls:'toan8.v2.',bai:39,css:'l8',mota:'10 chương, 39 bài: đa thức, tứ giác, định lí Thalès, phân thức, hàm số bậc nhất, tam giác đồng dạng, hình chóp đều'},
  9:{ls:'toan9.v1.',bai:32,css:'l9',mota:'10 chương, 32 bài: hệ phương trình, căn thức, hệ thức lượng, đường tròn, hàm số y = ax², tần số, xác suất, hình trụ, nón, cầu'}
};
var CHUNG=['vendor/katex/katex.min.js','vendor/katex/auto-render.min.js','vendor/three/three.min.js'];
var RIENG=['data/lessons.js','data/formulas.js','js/settings.js','js/models3d.js','js/graphs.js','js/book.js','js/ai.js','js/tutor.js','js/app.js'];
var CONG=38360, CONGCU={8:38358,9:38359}; // cổng của TuHocToan.exe và của Toan8.exe, Toan9.exe trước đây

function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function put(k,v){try{localStorage.setItem(k,v);}catch(e){}}
function json(s){try{return JSON.parse(s);}catch(e){return null;}}

var m=/[?&]lop=([89])(?!\d)/.exec(location.search), lop=m?+m[1]:0;
if(!lop&&/^#\/./.test(location.hash)){location.replace('?lop=8'+location.hash);return;} // link cũ của trang Toán 8

var gop=!!document.querySelector('script[data-tep]'); // bản gộp một file
var trongExe=location.protocol==='http:'&&location.port===String(CONG);
window.THT={
  lop:lop,
  settingsKey:'tuhoctoan.v1.settings',
  geminiKey:'tuhoctoan.v1.gemini',
  videos:gop?'videos/lop'+lop+'/':'../toan'+lop+'/videos/',
  ver:{v:'2.0.0',d:'24/12/2026',author:'GV. Lê Minh Du Tử',
    log:[['2.0.0','24/12/2026','Ghép Toán 8 (bản 1.3.0) và Toán 9 (bản 1.0.0) thành một app, chọn lớp ngay trong app; giữ tiến độ đã học, dùng chung tùy chỉnh và khóa Gemini']]}
};
document.getElementById('ver').textContent=THT.ver.v;
if(trongExe){var ping=function(){fetch('/ping').catch(function(){});};setInterval(ping,5000);ping();}

/* Tùy chỉnh và khóa Gemini dùng chung hai lớp; lần đầu lấy lại từ bản Toán 8 hoặc Toán 9 cũ */
function keThua(){
  [['settings',THT.settingsKey],['gemini',THT.geminiKey]].forEach(function(x){
    if(get(x[1])!==null)return;
    var cu=get(LOP[8].ls+x[0]); if(cu===null)cu=get(LOP[9].ls+x[0]);
    if(cu!==null)put(x[1],cu);
  });
}
keThua();

function nap(tep,xong){
  var i=0;
  (function tiep(){
    if(i>=tep.length){if(xong)xong();return;}
    var t=tep[i++], s=document.createElement('script');
    if(gop){s.textContent=document.querySelector('script[data-tep="'+t+'"]').textContent;document.body.appendChild(s);tiep();}
    else{s.src='../'+t;s.onload=tiep;document.body.appendChild(s);}
  })();
}

/* ---------- Trang chọn lớp ---------- */
function tienDo(n){
  var c=LOP[n],xong=0,dang=0;
  for(var i=1;i<=c.bai;i++){var s=json(get(c.ls+'score.b'+i));if(s){if(s.c===s.t)xong++;else dang++;}}
  return {xong:xong,dang:dang};
}
function chonLop(){
  var cuoi=get('tuhoctoan.v1.lop'),h='<h1>Em học lớp mấy?</h1><div class="chonlop">';
  [8,9].forEach(function(n){
    var c=LOP[n],p=tienDo(n),da=p.xong+p.dang;
    h+='<a class="'+c.css+'" href="?lop='+n+'"><b>Toán '+n+'</b><p>'+c.mota+'</p><div class="bar"><i style="width:'+(100*p.xong/c.bai)+'%"></i></div><small>'
      +(da?'Hoàn thành '+p.xong+'/'+c.bai+' bài'+(p.dang?', đang làm '+p.dang+' bài':''):'Chưa làm bài nào')+'</small><em>'+(cuoi===String(n)?'Học tiếp':'Vào học')+'</em></a>';
  });
  document.getElementById('app').innerHTML=h+'</div>';
}

/* ---------- Lấy tiến độ từ Toan8.exe, Toan9.exe cũ ----------
   Trình duyệt lưu tiến độ theo cổng, nên bản exe mới mở một khung ẩn ở cổng cũ để đọc rồi chép sang. */
function nhan(n,d){
  var ls=LOP[n].ls;
  Object.keys(d).forEach(function(k){
    if(k.indexOf(ls)!==0||typeof d[k]!=='string')return;
    var cu=get(k);
    if(cu===null){put(k,d[k]);return;}
    if(k.indexOf(ls+'score.')===0){var a=json(cu),b=json(d[k]);if(b&&(!a||b.c>a.c))put(k,d[k]);}
  });
}
function chuyenTuExeCu(){
  [8,9].forEach(function(n){
    var co='tuhoctoan.v1.dachuyen'+n; if(get(co))return;
    var goc='http://127.0.0.1:'+CONGCU[n], f=document.createElement('iframe');
    f.style.display='none';f.src=goc+'/chuyen';
    window.addEventListener('message',function(e){
      if(e.origin!==goc||e.source!==f.contentWindow||!e.data||!e.data.tuhoctoan)return;
      nhan(n,e.data.tuhoctoan);put(co,'1');f.remove();
      if(get(THT.settingsKey)===null||get(THT.geminiKey)===null){keThua();if(window.T8SET&&T8SET.reload)T8SET.reload();}
      chonLop();
    });
    document.body.appendChild(f);
  });
}

if(lop){
  put('tuhoctoan.v1.lop',String(lop));
  document.title='Toán '+lop+' – Tự học Toán';
  document.querySelector('.lop [data-lop="'+lop+'"]').classList.add('on');
  nap(CHUNG.map(function(t){return 'toan8/'+t;}).concat(RIENG.map(function(t){return 'toan'+lop+'/'+t;})));
}else{
  document.body.classList.add('chon');
  chonLop();
  nap(['toan8/js/settings.js'],function(){
    document.getElementById('set').onclick=function(){T8SET.open();};
    document.getElementById('about').onclick=function(){T8SET.open();var a=document.querySelector('#t8set .ts-about');if(a)a.scrollIntoView();};
    if(trongExe)chuyenTuExeCu();
  });
}
/* Quay lại trang chọn lớp bằng nút Back: tính lại tiến độ */
window.addEventListener('pageshow',function(e){if(e.persisted&&!lop)chonLop();});
})();
