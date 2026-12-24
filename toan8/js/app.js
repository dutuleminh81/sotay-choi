(function(){
'use strict';
var D=window.T8DATA, app=document.getElementById('app');
var LS='toan8.v2.';
var byId={}; D.lessons.forEach(function(l){byId[l.id]=l;});
var chapOf={}; D.chapters.forEach(function(c){chapOf[c.n]=c;});
var STRAND={ds:'Đại số',hh:'Hình học',tk:'Thống kê – Xác suất',hd:'Trải nghiệm'};
var filter='all', curModel=null;

function store(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(LS+k)||'null');localStorage.setItem(LS+k,JSON.stringify(v));}catch(e){return null;}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function math(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});}
function lessonsOf(n){return D.lessons.filter(function(l){return l.chap===n;});}
function best(id){var s=store('score.'+id);return s?s:null;}
function chapProgress(n){var ls=lessonsOf(n),done=0;ls.forEach(function(l){var b=best(l.id);if(b&&b.c===b.t)done++;});return {done:done,total:ls.length};}
function chapLabel(c){return c.n<=10?'Chương '+c.code+'. '+c.title:c.title;}
function disposeModel(){if(curModel){try{curModel.dispose();}catch(e){}curModel=null;}}

/* ---------- Trang chủ ---------- */
function home(){
  var h='<h1>Toán 8 – Kết nối tri thức với cuộc sống</h1>';
  h+='<a class="bookcta" href="#/sach"><span>📖</span><div><b>Sách 3D Toán 8</b><br>Cuốn sách đặt trên bàn học: lật từng trang, đọc lý thuyết bên trái, mô hình 3D nổi lên ở trang phải.</div><em>Mở sách →</em></a>';
  h+='<div class="filters">'+['all','ds','hh','tk','hd'].map(function(k){return '<button data-f="'+k+'" class="'+(filter===k?'on':'')+'">'+(k==='all'?'Tất cả':STRAND[k])+'</button>';}).join('')+'</div>';
  [1,2].forEach(function(vol){
    h+='<h2>Tập '+vol+'</h2><div class="grid">';
    D.chapters.filter(function(c){return c.vol===vol&&(filter==='all'||c.strand===filter);}).forEach(function(c){
      var p=chapProgress(c.n), ls=lessonsOf(c.n);
      h+='<a class="card '+c.strand+'" href="#/chuong/'+c.n+'"><h3>'+esc(chapLabel(c))+'</h3><div class="meta">'+STRAND[c.strand]+' · '+ls.length+' mục · 3D tương tác</div><div class="bar"><i style="width:'+(p.total?100*p.done/p.total:0)+'%"></i></div><div class="meta">Hoàn thành '+p.done+'/'+p.total+'</div></a>';
    });
    h+='</div>';
  });
  app.innerHTML=h;
  app.querySelectorAll('[data-f]').forEach(function(b){b.onclick=function(){filter=b.dataset.f;home();};});
}

/* ---------- Trang chương ---------- */
function chapter(n){
  var c=chapOf[n]; if(!c) return notFound();
  var h='<div class="crumb"><a href="#/">Mục lục</a> › Tập '+c.vol+'</div><h1>'+esc(chapLabel(c))+'</h1><ul class="list">';
  lessonsOf(n).forEach(function(l){
    var b=best(l.id);
    h+='<li><a href="#/bai/'+l.id+'">'+esc(l.title)+'</a>'+(l.model?'<span class="badge">3D</span>':'')+'<span class="badge">'+(l.bank?100:l.ex.length)+' câu</span>'+(/^b\d+$/.test(l.id)?'<span class="badge">🎬</span>':'')+(b?'<span class="badge '+(b.c===b.t?'ok':'')+'">'+b.c+'/'+b.t+'</span>':'')+'</li>';
  });
  app.innerHTML=h+'</ul>';
}

/* ---------- Bài tập (dùng chung cho bài học và đề) ---------- */
function exHTML(q,i,pfx){
  var h='<div class="ex" data-i="'+i+'"><div><span class="qn">Câu '+(i+1)+'.</span>'+q.q+'</div>';
  if(q.t==='mc'){h+='<div class="opts">'+q.c.map(function(c,j){return '<label><input type="radio" name="'+pfx+i+'" value="'+j+'"> '+String.fromCharCode(65+j)+'. '+c+'</label>';}).join('')+'</div>';}
  else if(q.t==='tf'){h+='<div class="opts"><label><input type="radio" name="'+pfx+i+'" value="1"> Đúng</label><label><input type="radio" name="'+pfx+i+'" value="0"> Sai</label></div>';}
  else {h+='<div style="margin:.4rem 0">Đáp số: <input type="text" inputmode="decimal" size="10" name="'+pfx+i+'"></div>';}
  h+='<div class="gvonly ans">Đáp án: '+ansText(q)+'</div><div class="fb"></div></div>';
  return h;
}
function ansText(q){
  if(q.t==='mc')return String.fromCharCode(65+q.a)+'. '+q.c[q.a];
  if(q.t==='tf')return q.a?'Đúng':'Sai';
  return String(q.a).replace('.',',');
}
function parseNum(s){
  s=String(s).trim().replace(/\s/g,'').replace('−','-');
  if(!s)return NaN;
  var m=s.match(/^(-?\d+(?:[.,]\d+)?)\/(-?\d+(?:[.,]\d+)?)$/);
  if(m)return parseFloat(m[1].replace(',','.'))/parseFloat(m[2].replace(',','.'));
  if((s.match(/\./g)||[]).length>1)s=s.replace(/\./g,'');
  return parseFloat(s.replace(',','.'));
}
function check(q,root,pfx,i){
  if(q.t==='num'){
    var v=parseNum(root.querySelector('[name="'+pfx+i+'"]').value);
    if(isNaN(v))return null;
    return Math.abs(v-q.a)<=(q.tol||1e-6);
  }
  var r=root.querySelector('[name="'+pfx+i+'"]:checked'); if(!r)return null;
  return q.t==='mc'?(+r.value===q.a):((r.value==='1')===q.a);
}
function grade(qs,root,pfx){
  var c=0;
  qs.forEach(function(q,i){
    var box=root.querySelector('.ex[data-i="'+i+'"]'), fb=box.querySelector('.fb'), r=check(q,root,pfx,i);
    if(r)c++;
    fb.className='fb '+(r?'ok':'bad');
    fb.innerHTML=(r?'✅ Đúng. ':(r===null?'⚠️ Chưa trả lời. ':'❌ Chưa đúng. ')+'Đáp án: <b>'+ansText(q)+'</b>. ')+(q.e||'');
    math(fb);
  });
  return c;
}

/* ---------- Trang bài học ---------- */
function lesson(id){
  var l=byId[id]; if(!l) return notFound();
  var c=chapOf[l.chap], list=lessonsOf(l.chap), k=list.indexOf(l);
  var h='<div class="crumb"><a href="#/">Mục lục</a> › <a href="#/chuong/'+c.n+'">'+esc(chapLabel(c))+'</a></div><h1>'+esc(l.title)+'</h1>';
  if(l.goals&&l.goals.length)h+='<div class="sec"><b>Mục tiêu bài học</b><ul>'+l.goals.map(function(g){return '<li>'+g+'</li>';}).join('')+'</ul><div class="meta" style="color:var(--mute);font-size:.88rem">Yêu cầu cần đạt theo Chương trình GDPT 2018: <i>Đang bổ sung</i>.</div></div>';
  if(/^b\d+$/.test(l.id))h+='<div class="sec"><h2 style="margin-top:0">🎬 Video lý thuyết</h2><video id="vid" controls preload="metadata" style="width:100%;border-radius:10px;background:#0f1626" src="'+(window.THT?THT.videos:'videos/')+l.id+'.mp4"></video><div id="vidmsg" class="warn" style="display:none">Không tìm thấy video. Hãy đặt thư mục <b>videos</b> cạnh file '+(window.THT?'TuHocToan':'Toan8')+'.html (hoặc dùng '+(window.THT?'TuHocToan':'Toan8')+'.exe, đã kèm sẵn video).</div></div>';
  if(l.model)h+='<div class="sec" style="padding:0;background:none;box-shadow:none"><h2 style="margin-top:0">🧊 Mô hình 3D tương tác <a class="badge" style="font-size:.85rem;vertical-align:middle" href="#/sach/'+l.id+'">📖 Mở trong Sách 3D</a></h2><div id="m3d"></div></div>';
  if(l.theory.length)h+='<div class="sec"><h2 style="margin-top:0">📘 Lý thuyết</h2>'+l.theory.join('')+'</div>';
  if(l.mistakes.length)h+='<div class="sec warn"><b>⚠️ Lỗi hay gặp</b><ul>'+l.mistakes.map(function(m){return '<li>'+m+'</li>';}).join('')+'</ul></div>';
  if(l.examples.length)h+='<div class="sec"><h2 style="margin-top:0">✏️ Ví dụ</h2>'+l.examples.map(function(e,i){return '<div class="ex"><b>Ví dụ '+(i+1)+'.</b> '+e.q+'<details class="sol"'+(document.body.classList.contains('gv')?' open':'')+'><summary>Xem lời giải</summary>'+e.a+'</details></div>';}).join('')+'</div>';
  var PARTS=l.bank?[['mc','Phần I. Trắc nghiệm 4 đáp án'],['tf','Phần II. Đúng / Sai'],['sa','Phần III. Trả lời ngắn']]:[['ex','Bài tập tự chấm']];
  h+='<div class="sec" id="exs"><h2 style="margin-top:0">🎯 Bài tập tự chấm'+(l.bank?' (100 câu)':'')+'</h2>';
  if(l.bank)h+='<div class="filters" id="tabs">'+PARTS.map(function(p,i){var b=best(l.id+'.'+p[0]);return '<button data-p="'+i+'">'+p[1]+' ('+l.bank[p[0]].length+')'+(b?' · '+b.c+'/'+b.t:'')+'</button>';}).join('')+'</div>';
  h+='<div class="meta" style="color:var(--mute);font-size:.88rem">Số thập phân dùng dấu phẩy hoặc chấm (2,5 hoặc 2.5); có thể nhập phân số như 3/4.</div><div id="part"></div></div>';
  h+='<p>'+(k>0?'<a href="#/bai/'+list[k-1].id+'">← '+esc(list[k-1].title)+'</a>':'')+'<span style="float:right">'+(k<list.length-1?'<a href="#/bai/'+list[k+1].id+'">'+esc(list[k+1].title)+' →</a>':'')+'</span></p>';
  app.innerHTML=h; math(app);
  var ex=document.getElementById('exs'),part=document.getElementById('part');
  function showPart(pi){
    var key=PARTS[pi][0],qs=l.bank?l.bank[key]:l.ex,sk=l.bank?l.id+'.'+key:l.id;
    if(l.bank)app.querySelectorAll('#tabs button').forEach(function(b){b.classList.toggle('on',+b.dataset.p===pi);});
    part.innerHTML=(l.bank?'<h3>'+PARTS[pi][1]+'</h3>':'')+qs.map(function(q,i){return exHTML(q,i,'q');}).join('')+'<p><button class="pri" id="chk">Chấm '+(l.bank?'phần này':'bài')+'</button> <button id="rst">Làm lại</button> <span class="score" id="sc"></span></p>';
    math(part);
    document.getElementById('chk').onclick=function(){
      var n=grade(qs,part,'q'),b=best(sk);
      document.getElementById('sc').textContent='Điểm: '+n+'/'+qs.length+(n===qs.length?' 🎉':'');
      if(!b||n>b.c)store('score.'+sk,{c:n,t:qs.length});
      if(l.bank){var tot=0,all=0;['mc','tf','sa'].forEach(function(k2){var x=best(l.id+'.'+k2);if(x){tot+=x.c;}all+=l.bank[k2].length;});var ob=best(l.id);if(!ob||tot>ob.c)store('score.'+l.id,{c:tot,t:all});}
    };
    document.getElementById('rst').onclick=function(){showPart(pi);window.scrollTo(0,ex.offsetTop-70);};
  }
  if(l.bank)app.querySelectorAll('#tabs button').forEach(function(b){b.onclick=function(){showPart(+b.dataset.p);};});
  showPart(0);
  var vd=document.getElementById('vid');
  if(vd)vd.addEventListener('error',function(){var m=document.getElementById('vidmsg');if(m)m.style.display='block';},true);
  if(l.model&&window.T8M)curModel=T8M.mount(document.getElementById('m3d'),l.model);
}

/* ---------- Công thức ---------- */
function formulas(){
  var h='<h1>Bảng công thức Toán 8</h1><div class="grid">';
  T8FORM.forEach(function(g){h+='<div class="card"><h3><a href="#/bai/'+g.l+'">'+esc(g.h)+'</a></h3><ul>'+g.f.map(function(f){return '<li>'+f+'</li>';}).join('')+'</ul></div>';});
  app.innerHTML=h+'</div><p><button onclick="print()">🖨️ In bảng công thức</button></p>'; math(app);
}

/* ---------- Thuật ngữ ---------- */
function glossary(){
  var g=D.glossary.slice().sort(function(a,b){return a.t.localeCompare(b.t,'vi');});
  app.innerHTML='<h1>Bảng tra cứu thuật ngữ</h1><div class="sec"><table class="tbl"><tr><th>Thuật ngữ</th><th>Giải thích</th><th>Bài</th></tr>'+g.map(function(x){return '<tr><td><b>'+esc(x.t)+'</b></td><td>'+esc(x.d)+'</td><td><a href="#/bai/'+x.l+'">'+esc(byId[x.l].title.split('.')[0])+'</a></td></tr>';}).join('')+'</table></div>';
}

/* ---------- Đề kiểm tra ---------- */
var EXAMS={'15':{n:8,min:15,name:'Kiểm tra 15 phút'},'45':{n:15,min:45,name:'Kiểm tra 1 tiết'},'ck':{n:30,min:90,name:'Kiểm tra cuối kì'}};
var timer=null;
function examMenu(){
  var opts='<option value="all">Cả năm</option><option value="v1">Học kì I (Ch. I–V)</option><option value="v2">Học kì II (Ch. VI–X)</option>'+D.chapters.filter(function(c){return c.n<=10;}).map(function(c){return '<option value="'+c.n+'">'+esc(chapLabel(c))+'</option>';}).join('');
  var h='<h1>Đề kiểm tra</h1><div class="sec"><p>Phạm vi: <select id="scope">'+opts+'</select></p><div class="grid">';
  Object.keys(EXAMS).forEach(function(k){var e=EXAMS[k];h+='<div class="card"><h3>'+e.name+'</h3><div class="meta">'+e.n+' câu · '+e.min+' phút · rút ngẫu nhiên</div><p><button class="pri" data-k="'+k+'">Bắt đầu</button></p></div>';});
  app.innerHTML=h+'</div></div>';
  app.querySelectorAll('[data-k]').forEach(function(b){b.onclick=function(){location.hash='#/de/'+b.dataset.k+'/'+document.getElementById('scope').value;};});
}
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function exam(k,scope){
  var e=EXAMS[k]; if(!e)return notFound();
  var pool=[];
  D.lessons.forEach(function(l){
    var ok=scope==='all'?l.chap<=10:scope==='v1'?l.chap<=5:scope==='v2'?(l.chap>=6&&l.chap<=10):String(l.chap)===scope;
    if(ok)(l.bank?l.bank.mc.concat(l.bank.tf,l.bank.sa):l.ex).forEach(function(q){pool.push(q);});
  });
  var qs=shuffle(pool).slice(0,e.n), end=Date.now()+e.min*60000, done=false;
  app.innerHTML='<div class="timer" id="tm"></div><div class="crumb"><a href="#/de">Đề kiểm tra</a></div><h1>'+e.name+'</h1><div class="sec" id="ex">'+qs.map(function(q,i){return exHTML(q,i,'e');}).join('')+'<p><button class="pri" id="sub">Nộp bài</button> <span class="score" id="sc"></span></p></div>';
  math(app);
  var root=document.getElementById('ex');
  function submit(){if(done)return;done=true;clearInterval(timer);var n=grade(qs,root,'e');document.getElementById('sc').textContent='Kết quả: '+n+'/'+qs.length+' câu – điểm '+(Math.round(n/qs.length*100)/10).toString().replace('.',',')+'/10';document.getElementById('sub').disabled=true;}
  document.getElementById('sub').onclick=submit;
  clearInterval(timer);
  timer=setInterval(function(){var s=Math.max(0,Math.round((end-Date.now())/1000));var t=document.getElementById('tm');if(!t){clearInterval(timer);return;}t.textContent='⏱ '+Math.floor(s/60)+':'+('0'+s%60).slice(-2);if(!s)submit();},500);
}

/* ---------- Tìm kiếm ---------- */
function search(q){
  q=q.toLowerCase().normalize('NFC');
  var r=D.lessons.filter(function(l){return (l.title+' '+l.theory.join(' ')).toLowerCase().indexOf(q)>=0;});
  app.innerHTML='<h1>Kết quả tìm “'+esc(q)+'”</h1><ul class="list">'+(r.length?r.map(function(l){return '<li><a href="#/bai/'+l.id+'">'+esc(l.title)+'</a><span class="badge">'+esc(chapOf[l.chap].code)+'</span></li>';}).join(''):'<li>Không tìm thấy bài phù hợp.</li>')+'</ul>';
}
function notFound(){app.innerHTML='<h1>Không tìm thấy trang</h1><p><a href="#/">Về mục lục</a></p>';}

function route(){
  disposeModel(); clearInterval(timer);
  var p=(location.hash.replace(/^#\/?/,'')||'').split('/');
  if(window.T8TUTOR){if(p[0]==='bai'||p[0]==='sach')T8TUTOR.attach(p[1]||'');else T8TUTOR.detach();}
  if(p[0]==='sach'){if(window.T8BOOK)T8BOOK.open(p[1]);return;}
  if(window.T8BOOK)T8BOOK.close();
  if(!p[0])home();
  else if(p[0]==='chuong')chapter(+p[1]);
  else if(p[0]==='bai')lesson(p[1]);
  else if(p[0]==='cong-thuc')formulas();
  else if(p[0]==='thuat-ngu')glossary();
  else if(p[0]==='de'&&p[1])exam(p[1],p[2]||'all');
  else if(p[0]==='de')examMenu();
  else if(p[0]==='tim')search(decodeURIComponent(p[1]||''));
  else notFound();
  window.scrollTo(0,0);
}
document.getElementById('q').addEventListener('keydown',function(e){if(e.key==='Enter'&&this.value.trim())location.hash='#/tim/'+encodeURIComponent(this.value.trim());});
document.getElementById('gv').onclick=function(){document.body.classList.toggle('gv');store('gv',document.body.classList.contains('gv'));};
if(store('gv'))document.body.classList.add('gv');
document.getElementById('set').onclick=function(){T8SET.open();};
document.getElementById('about').onclick=function(){T8SET.open();setTimeout(function(){var a=document.querySelector('#t8set .ts-about');if(a)a.scrollIntoView();},30);};
if(window.T8VER)document.getElementById('ver').textContent=T8VER.v;
window.addEventListener('hashchange',route);
window.T8APP={byId:byId,parseNum:parseNum};
route();
})();
/* Khi chạy qua Toan8.exe: báo cho chương trình biết trang còn mở */
if(location.protocol==='http:'&&location.port==='38358'){setInterval(function(){fetch('/ping').catch(function(){});},5000);fetch('/ping').catch(function(){});}
