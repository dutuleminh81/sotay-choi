/* Gia sư cho từng bài — chạy hoàn toàn trên máy, không cần mạng.
   Trả lời dựa trên lý thuyết, ví dụ, lỗi hay gặp, công thức, thuật ngữ và ngân hàng câu hỏi của bài. */
(function(){
'use strict';
var D=window.T8DATA,byId={};D.lessons.forEach(function(l){byId[l.id]=l;});
var S={id:null,open:false,practice:null,ex:0,score:{c:0,t:0},more:null,hist:[],busy:null};
var btn,panel,log,inp,chips;

function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function norm(s){return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d');}
function strip(h){return String(h).replace(/<[^>]+>/g,' ').replace(/&nbsp;/g,' ').replace(/\s+/g,' ').trim();}
function plain(h){return strip(String(h).replace(/\$[^$]*\$/g,' '));}
function math(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});}
function pick(a){return a[Math.floor(Math.random()*a.length)];}
var STOP={};('la gi cua va co cac nhung mot cho toi em minh ban hay giup the nao sao vay nhu khi thi duoc khong nao ve trong voi de bai nay hoi oi a a nhe a?').split(' ').forEach(function(w){STOP[w]=1;});
function toks(s){return norm(plain(s)).split(/[^a-z0-9]+/).filter(function(w){return w.length>1&&!STOP[w];});}

function L(){return byId[S.id];}
function blocks(l){
  if(l._tb)return l._tb;var out=[];
  l.theory.forEach(function(h){out.push({k:'Lý thuyết',h:h});});
  (l.examples||[]).forEach(function(e,i){out.push({k:'Ví dụ '+(i+1),h:'<p>'+e.q+'</p><p><i>Lời giải:</i> '+e.a+'</p>'});});
  (l.mistakes||[]).forEach(function(m){out.push({k:'Lưu ý',h:'<p>'+m+'</p>'});});
  D.glossary.filter(function(g){return g.l===l.id;}).forEach(function(g){out.push({k:'Thuật ngữ',h:'<p><b>'+esc(g.t)+'</b>: '+esc(g.d)+'</p>',g:g});});
  (window.T8FORM||[]).filter(function(f){return f.l===l.id;}).forEach(function(f){out.push({k:'Công thức',h:'<ul>'+f.f.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul>'});});
  out.forEach(function(b){b.t=toks(b.h);b.s=' '+b.t.join(' ')+' ';});
  l._tb=out;return out;
}
function search(q,l){
  var qt=toks(q);if(!qt.length)return [];
  var bl=blocks(l),N=bl.length,df={};qt.forEach(function(w){df[w]=bl.filter(function(b){return b.s.indexOf(' '+w+' ')>=0;}).length;});
  var res=bl.map(function(b){var sc=0;qt.forEach(function(w,i){if(b.s.indexOf(' '+w+' ')>=0)sc+=Math.log(1+N/(df[w]||1));if(i&&b.s.indexOf(' '+qt[i-1]+' '+w+' ')>=0)sc+=1.5;});return{b:b,sc:sc};});
  return res.filter(function(r){return r.sc>0;}).sort(function(a,b){return b.sc-a.sc;});
}
function glossaryFind(q){
  var n=' '+norm(q)+' ',best=null;
  D.glossary.forEach(function(g){var t=norm(g.t);if(n.indexOf(t)>=0&&(!best||t.length>norm(best.t).length))best=g;});
  return best;
}

/* ---------- giao diện ---------- */
function build(){
  if(btn)return;
  btn=document.createElement('button');btn.id='t8tutor-btn';btn.innerHTML='🤖 <span>Gia sư</span>';btn.title='Hỏi gia sư của bài này';btn.onclick=toggle;
  panel=document.createElement('div');panel.id='t8tutor';panel.setAttribute('role','dialog');panel.setAttribute('aria-label','Gia sư');
  panel.innerHTML='<div class="tt-h"><div><b>🤖 Gia sư</b> <small class="tt-mode"></small><div class="tt-les"></div></div><button class="tt-x" aria-label="Đóng">✕</button></div>'
    +'<div class="tt-log" aria-live="polite"></div><div class="tt-chips"></div>'
    +'<form class="tt-in"><input type="text" placeholder="Hỏi về bài này, hoặc nhập đáp án…" aria-label="Câu hỏi"><button type="submit">Gửi</button></form>';
  document.body.appendChild(btn);document.body.appendChild(panel);
  log=panel.querySelector('.tt-log');inp=panel.querySelector('input');chips=panel.querySelector('.tt-chips');
  panel.querySelector('.tt-x').onclick=toggle;
  panel.querySelector('form').onsubmit=function(e){e.preventDefault();var t=inp.value.trim();if(!t)return;inp.value='';user(esc(t));answer(t);};
  log.addEventListener('click',function(e){var b=e.target.closest('[data-act]');if(!b)return;act(b.dataset.act,b.dataset.v,b);});
  chips.addEventListener('click',function(e){var b=e.target.closest('[data-act]');if(!b)return;user(esc(b.textContent));act(b.dataset.act,b.dataset.v,b);});
  setChips();mode();
}
function aiOn(){return window.T8AI&&T8AI.ready();}
function mode(){if(!panel)return;var on=aiOn();panel.querySelector('.tt-mode').textContent=on?'✨ AI Gemini đang bật':'chạy ngay trên máy, không cần mạng';panel.classList.toggle('ai',!!on);inp.placeholder=on?'Hỏi bất kì điều gì về bài, hoặc nhập đáp án…':'Hỏi về bài này, hoặc nhập đáp án…';}
document.addEventListener('t8ai',mode);window.addEventListener('online',mode);window.addEventListener('offline',mode);
function setChips(){
  chips.innerHTML=[['sum','📘 Tóm tắt'],['form','🧮 Công thức'],['ex','✏️ Ví dụ'],['mis','⚠️ Lỗi hay gặp'],['prac','🎯 Luyện 1 câu'],['hint','💡 Gợi ý'],['gl','📖 Thuật ngữ']].map(function(c){return '<button data-act="'+c[0]+'">'+c[1]+'</button>';}).join('');
}
function bot(h,extra){var d=document.createElement('div');d.className='tt-m bot';d.innerHTML=h+(extra||'');log.appendChild(d);math(d);log.scrollTop=log.scrollHeight;return d;}
function user(h){var d=document.createElement('div');d.className='tt-m me';d.innerHTML=h;log.appendChild(d);log.scrollTop=log.scrollHeight;}
function toggle(){S.open=!S.open;mode();panel.classList.toggle('on',S.open);btn.classList.toggle('on',S.open);if(S.open){if(!log.children.length)greet();setTimeout(function(){inp.focus();},50);}}
function greet(){var l=L();bot('Chào em! Mình là gia sư của <b>'+esc(l.title)+'</b>. Em có thể hỏi mình về nội dung bài (ví dụ: <i>“'+esc(sampleQ(l))+'”</i>), nhờ tóm tắt, xem công thức, hoặc bấm <b>🎯 Luyện 1 câu</b> để làm bài cùng mình.');}
function sampleQ(l){var g=D.glossary.filter(function(x){return x.l===l.id;})[0];return g?g.t+' là gì?':'Tóm tắt bài này giúp mình';}

/* ---------- các hành động ---------- */
function act(a,v,b){
  var l=L();
  if(a==='sum'){var h='<p><b>Bài này em cần nắm:</b></p><ul>'+(l.goals||[]).map(function(g){return '<li>'+g+'</li>';}).join('')+'</ul>';
    var th=l.theory.slice(0,3).map(compact).join('');bot(h+th,l.theory.length>3?more(l.theory.slice(3).map(compact).join('')):'');}
  else if(a==='form'){var f=(window.T8FORM||[]).filter(function(x){return x.l===l.id;});var boxes=l.theory.filter(function(h){return /class="box"|\$\$/.test(h);});
    if(f.length)bot('<p><b>Công thức chính:</b></p><ul>'+[].concat.apply([],f.map(function(x){return x.f;})).map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul>');
    else if(boxes.length)bot('<p><b>Kiến thức trọng tâm:</b></p>'+boxes.map(compact).join(''));
    else bot('Bài này không có công thức riêng. Em xem phần tóm tắt nhé.','<div class="tt-acts"><button data-act="sum">📘 Tóm tắt</button></div>');}
  else if(a==='ex'){var ex=l.examples||[];if(!ex.length){bot('Bài này chưa có ví dụ mẫu. Mình đưa em một câu luyện tập nhé.');act('prac');return;}
    var e=ex[S.ex%ex.length];S.ex++;bot('<p><b>Ví dụ:</b> '+e.q+'</p><p>Em thử tự làm trước, rồi bấm xem lời giải.</p>','<div class="tt-acts"><button data-act="sol" data-v="'+((S.ex-1)%ex.length)+'">Xem lời giải</button>'+(ex.length>1?'<button data-act="ex">Ví dụ khác</button>':'')+'</div>');}
  else if(a==='sol'){var e2=(l.examples||[])[+v];if(e2){if(b)b.disabled=true;bot('<p><b>Lời giải:</b> '+e2.a+'</p>');}}
  else if(a==='mis'){var m=l.mistakes||[];bot(m.length?'<p><b>Những lỗi hay gặp ở bài này:</b></p><ul>'+m.map(function(x){return '<li>'+x+'</li>';}).join('')+'</ul>':'Bài này không có lỗi nào đặc biệt cần lưu ý.');}
  else if(a==='gl'){var g=D.glossary.filter(function(x){return x.l===l.id;});bot(g.length?'<p><b>Thuật ngữ trong bài:</b></p><ul>'+g.map(function(x){return '<li><b>'+esc(x.t)+'</b>: '+esc(x.d)+'</li>';}).join('')+'</ul>':'Bài này không có thuật ngữ mới. Em có thể hỏi “… là gì?” với bất kì thuật ngữ nào trong chương trình.');}
  else if(a==='prac')practice();
  else if(a==='hint')hint();
  else if(a==='ans')check(v,b);
  else if(a==='more'){if(b)b.remove();if(S.more){bot(S.more);S.more=null;}}
  else if(a==='show'){reveal();}
}
function compact(h){return h.replace(/<div class="box">/g,'<div class="tt-box">');}
function more(h){S.more=h;return '<div class="tt-acts"><button data-act="more">Xem tiếp</button></div>';}
function pool(l){if(l.bank)return [].concat(l.bank.mc,l.bank.tf,l.bank.sa);return (l.ex||[]).slice();}
function practice(){
  var l=L(),p=pool(l);if(!p.length){bot('Mục này chưa có câu luyện tập.');return;}
  var q=pick(p);S.practice={q:q,tries:0,elim:[]};
  var h='<p><b>Câu luyện tập</b> ('+(q.t==='mc'?'trắc nghiệm':q.t==='tf'?'đúng hay sai':'trả lời ngắn')+'):</p><p>'+q.q+'</p>';
  var acts='<div class="tt-acts tt-opts">';
  if(q.t==='mc')acts+=q.c.map(function(c,i){return '<button data-act="ans" data-v="'+i+'">'+String.fromCharCode(65+i)+'. '+c+'</button>';}).join('');
  else if(q.t==='tf')acts+='<button data-act="ans" data-v="1">Đúng</button><button data-act="ans" data-v="0">Sai</button>';
  else acts+='<span class="tt-note">Nhập đáp số vào ô bên dưới rồi bấm Gửi (số thập phân dùng dấu phẩy, phân số viết a/b).</span>';
  acts+='</div><div class="tt-acts"><button data-act="hint">💡 Gợi ý</button><button data-act="show">Xem đáp án</button></div>';
  bot(h,acts);
}
function parseNum(s){return window.T8APP&&T8APP.parseNum?T8APP.parseNum(s):parseFloat(String(s).replace(',','.'));}
function asAnswer(t){
  var p=S.practice;if(!p)return null;var q=p.q,n=norm(t).trim();
  if(q.t==='mc'){var m=n.match(/^(?:dap an |chon |cau )?([abcd])[.)]?$/);if(m)return 'abcd'.indexOf(m[1]);return null;}
  if(q.t==='tf'){if(/^(dung|d|true|co|phai)$/.test(n))return 1;if(/^(sai|s|false|khong)$/.test(n))return 0;return null;}
  var v=parseNum(t.replace(/^(?:x\s*=|=|dap so:?|kq:?)\s*/i,''));return isNaN(v)?null:v;
}
function check(v,b){
  var p=S.practice;if(!p)return;var q=p.q,ok;
  if(q.t==='mc')ok=+v===q.a;else if(q.t==='tf')ok=(+v===1)===q.a;else ok=Math.abs(+v-q.a)<=(q.tol||1e-6);
  p.tries++;
  if(b){var box=b.closest('.tt-opts');if(box)box.querySelectorAll('button').forEach(function(x){if(x.dataset.v===String(v))x.classList.add(ok?'ok':'bad');});}
  if(ok){S.score.c++;S.score.t++;bot('<p>✅ <b>'+pick(['Chính xác!','Đúng rồi, giỏi lắm!','Tuyệt vời!'])+'</b></p>'+(q.e?'<p><i>Giải thích:</i> '+q.e+'</p>':'')+'<p class="tt-note">Em đã làm đúng '+S.score.c+'/'+S.score.t+' câu.</p>','<div class="tt-acts"><button data-act="prac">Câu tiếp theo</button></div>');S.practice=null;}
  else if(p.tries===1){bot('<p>❌ Chưa đúng. Em thử lại nhé!</p>'+hintText(q));}
  else{S.score.t++;bot('<p>❌ Vẫn chưa đúng. Đáp án là <b>'+ans(q)+'</b>.</p>'+(q.e?'<p><i>Giải thích:</i> '+q.e+'</p>':'')+'<p class="tt-note">Em đã làm đúng '+S.score.c+'/'+S.score.t+' câu.</p>','<div class="tt-acts"><button data-act="prac">Câu khác</button><button data-act="sum">Xem lại lý thuyết</button></div>');S.practice=null;}
}
function ans(q){if(q.t==='mc')return String.fromCharCode(65+q.a)+'. '+q.c[q.a];if(q.t==='tf')return q.a?'Đúng':'Sai';return String(q.a).replace('.',',');}
function hintText(q){
  var p=S.practice;
  if(q.t==='mc'){var w=[0,1,2,3].filter(function(i){return i!==q.a&&p.elim.indexOf(i)<0;});if(w.length>1){var k=pick(w);p.elim.push(k);return '<p>💡 Gợi ý: đáp án <b>không phải '+String.fromCharCode(65+k)+'</b>.</p>';}}
  var r=search(q.q,L())[0];
  if(r)return '<p>💡 Gợi ý: xem lại ý này trong bài:</p>'+compact(r.b.h);
  return '<p>💡 Gợi ý: đọc kĩ đề, xác định đại lượng đã biết và đại lượng cần tìm.</p>';
}
function hint(){if(!S.practice){bot('Em chưa làm câu nào. Bấm <b>🎯 Luyện 1 câu</b> để bắt đầu, khi bí thì bấm Gợi ý nhé.','<div class="tt-acts"><button data-act="prac">🎯 Luyện 1 câu</button></div>');return;}bot(hintText(S.practice.q));}
function reveal(){var p=S.practice;if(!p){bot('Hiện không có câu nào đang làm.');return;}S.score.t++;bot('<p>Đáp án: <b>'+ans(p.q)+'</b>.</p>'+(p.q.e?'<p><i>Giải thích:</i> '+p.q.e+'</p>':''),'<div class="tt-acts"><button data-act="prac">Câu khác</button></div>');S.practice=null;}

/* ---------- hiểu câu hỏi tự do ---------- */
function calc(t){
  var s=t.replace(/\s/g,'').replace(/×|x(?=\d)/g,'*').replace(/:/g,'/').replace(/÷/g,'/').replace(/\^/g,'**').replace(/(\d),(\d)/g,'$1.$2').replace(/−/g,'-');
  if(!/^[\d.+\-*/()]+$/.test(s.replace(/\*\*/g,'*'))||!/[+\-*/]/.test(s.slice(1)))return null;
  try{var v=Function('"use strict";return ('+s+')')();if(typeof v==='number'&&isFinite(v))return v;}catch(e){}return null;
}
function fmt(v){var r=Math.round(v*1e6)/1e6;return String(r).replace('.',',');}
function answer(t,offlineOnly){
  var n=norm(t),l=L();
  var a=asAnswer(t);if(a!==null){check(a);return;}
  if(!offlineOnly&&aiOn()){
    if(/^(cho (minh|em|toi) )?(luyen|lam) ?(tap|1 cau|mot cau|them|cau)|^(ra|cho) .*cau (luyen|hoi|tap)|^cau (khac|tiep)/.test(n))return act('prac');
    if(/^(xem )?dap an$/.test(n)&&S.practice)return reveal();
    aiAnswer(t);return;}
  if(/^(xin )?chao|^hello|^hi\b/.test(n)){bot('Chào em! Em muốn ôn phần nào của <b>'+esc(l.title)+'</b>?');return;}
  if(/cam on|thank/.test(n)){bot('Không có gì! Em cứ hỏi tiếp hoặc luyện thêm vài câu nhé 💪','<div class="tt-acts"><button data-act="prac">🎯 Luyện 1 câu</button></div>');return;}
  var cv=calc(t.replace(/^(tinh|tính)\s*/i,''));if(cv!==null){bot('<p>Kết quả: <b>'+fmt(cv)+'</b></p><p class="tt-note">(Mình tính theo thứ tự: lũy thừa → nhân, chia → cộng, trừ.)</p>');return;}
  if(/tom tat|tom lai|y chinh|noi dung chinh/.test(n))return act('sum');
  if(/cong thuc/.test(n))return act('form');
  if(/vi du/.test(n))return act('ex');
  if(/loi|sai lam|luu y|hay nham/.test(n))return act('mis');
  if(/luyen|bai tap|cau hoi|do vui|kiem tra|cho .*cau/.test(n))return act('prac');
  if(/goi y|bi qua|khong biet lam/.test(n))return act('hint');
  if(/dap an|xem ket qua/.test(n)&&S.practice)return reveal();
  if(/video/.test(n)){bot(/^b\d+$/.test(l.id)?'Video lý thuyết của bài nằm ở đầu trang bài học. <a href="#/bai/'+l.id+'">Mở trang bài học →</a>':'Mục này không có video riêng; em xem video của các bài trong chương nhé.');return;}
  if(/thuat ngu/.test(n))return act('gl');
  var g=glossaryFind(t);
  if(g&&/la gi|nghia|dinh nghia|khai niem|the nao la|hieu/.test(n)){bot('<p><b>'+esc(g.t)+'</b>: '+esc(g.d)+'</p>'+(g.l!==l.id&&byId[g.l]?'<p class="tt-note">Thuật ngữ này thuộc <a href="#/bai/'+g.l+'">'+esc(byId[g.l].title)+'</a>.</p>':''));return;}
  var r=search(t,l);
  if(r.length&&r[0].sc>=1.2){var top=r[0];var h='<p><b>Theo '+top.b.k.toLowerCase()+' của bài:</b></p>'+compact(top.b.h);
    if(r[1]&&r[1].sc>=top.sc*.75&&r[1].b!==top.b)h+='<p class="tt-note">Ý liên quan:</p>'+compact(r[1].b.h);bot(h);return;}
  if(g){bot('<p><b>'+esc(g.t)+'</b>: '+esc(g.d)+'</p>');return;}
  // tìm ở các bài khác
  var best=null;D.lessons.forEach(function(x){if(x.id===l.id)return;var rr=search(t,x)[0];if(rr&&rr.sc>=2.5&&(!best||rr.sc>best.sc))best={sc:rr.sc,l:x};});
  if(best){bot('Câu này có vẻ thuộc <a href="#/bai/'+best.l.id+'">'+esc(best.l.title)+'</a>. Em mở bài đó rồi hỏi gia sư của bài nhé.');return;}
  bot('<p>Mình chưa tìm thấy nội dung này trong bài. Mình là gia sư có sẵn trong trang, chỉ trả lời theo nội dung bài học, nên em thử hỏi ngắn gọn bằng từ khóa trong bài (ví dụ: <i>“'+esc(sampleQ(l))+'”</i>), hoặc chọn một nút bên dưới.</p>');
}


/* ---------- gia sư AI (Gemini) ---------- */
function lessonText(l){
  var t='BÀI: '+l.title+'\n';
  if(l.goals&&l.goals.length)t+='Mục tiêu: '+l.goals.map(strip).join('; ')+'\n';
  t+='LÝ THUYẾT:\n'+l.theory.map(strip).join('\n')+'\n';
  if(l.examples&&l.examples.length)t+='VÍ DỤ:\n'+l.examples.map(function(e,i){return (i+1)+'. '+strip(e.q)+' — Lời giải: '+strip(e.a);}).join('\n')+'\n';
  if(l.mistakes&&l.mistakes.length)t+='LỖI HAY GẶP:\n'+l.mistakes.map(strip).join('\n')+'\n';
  var g=D.glossary.filter(function(x){return x.l===l.id;});if(g.length)t+='THUẬT NGỮ:\n'+g.map(function(x){return x.t+': '+x.d;}).join('\n')+'\n';
  var f=(window.T8FORM||[]).filter(function(x){return x.l===l.id;});if(f.length)t+='CÔNG THỨC:\n'+[].concat.apply([],f.map(function(x){return x.f.map(strip);})).join('\n')+'\n';
  return t.slice(0,14000);
}
function sysPrompt(){
  var l=L(),p=S.practice;
  var s='Em là gia sư Toán lớp 9 (chương trình GDPT 2018, sách Kết nối tri thức với cuộc sống) trong trang web tự học của GV. Lê Minh Du Tử. '
   +'Người hỏi là học sinh lớp 9. Luôn trả lời bằng tiếng Việt, xưng "mình" và gọi học sinh là "em", giọng thân thiện, ngắn gọn, rõ ràng. '
   +'Giải thích từng bước, ưu tiên gợi ý để học sinh tự nghĩ trước khi đưa lời giải đầy đủ. Chỉ dùng kiến thức trong phạm vi Toán 9 trở xuống. '
   +'Viết công thức bằng LaTeX đặt trong $...$ (hoặc $$...$$ cho công thức riêng dòng); số thập phân dùng dấu phẩy. Có thể dùng **in đậm** và gạch đầu dòng. '
   +'Nếu câu hỏi không liên quan đến học tập, nhẹ nhàng đưa học sinh quay lại bài học. Không hỏi hay ghi nhận thông tin cá nhân của học sinh.\n\n'
   +'Học sinh đang học bài dưới đây; bám sát nội dung này khi trả lời:\n'+lessonText(l);
  if(p)s+='\nHọc sinh đang làm câu luyện tập: '+strip(p.q.q)+(p.q.c?' Các lựa chọn: '+p.q.c.map(function(c,i){return String.fromCharCode(65+i)+'. '+strip(c);}).join('; '):'')
    +'\nĐáp án đúng là: '+strip(ans(p.q))+'. KHÔNG được nói ra đáp án này; chỉ gợi ý cách làm, trừ khi học sinh đã trả lời sai hai lần hoặc xin xem đáp án.';
  return s;
}
function aiAnswer(t){
  var l=L(),id=S.id;if(S.busy){S.busy.abort();S.busy=null;}
  S.hist.push({role:'user',text:t});if(S.hist.length>12)S.hist=S.hist.slice(-12);
  var d=bot('<span class="tt-typing">✨ Đang suy nghĩ<i>.</i><i>.</i><i>.</i></span>');
  var ac=window.AbortController?new AbortController():null;S.busy=ac;
  var hist=S.hist.slice();if(hist[0].role!=='user')hist.shift();
  T8AI.ask(sysPrompt(),hist,ac&&ac.signal).then(function(r){
    if(S.id!==id)return;S.busy=null;S.hist.push({role:'model',text:r});
    d.innerHTML=T8AI.md(r)+'<div class="tt-ai">✨ Trả lời bởi AI Gemini, có thể sai. Em đối chiếu lại với bài học nhé.</div>';math(d);log.scrollTop=log.scrollHeight;
  },function(e){
    if(e&&e.name==='AbortError')return;S.busy=null;S.hist.pop();
    d.innerHTML='<p class="tt-note">⚠️ '+esc(e.message)+' Mình trả lời bằng gia sư có sẵn nhé:</p>';
    answer(t,true);
  });
}

/* ---------- gắn vào bài ---------- */
function attach(id){
  if(!byId[id])return detach();
  if(window.T8SET&&T8SET.get('tutor')==='off'){detach();return;}
  build();btn.style.display='';
  if(S.id!==id){var had=S.id&&log.children.length;S.id=id;S.practice=null;S.ex=0;S.more=null;S.hist=[];if(S.busy){S.busy.abort();S.busy=null;}
    panel.querySelector('.tt-les').textContent=byId[id].title;
    if(had)bot('<div class="tt-sep">Chuyển sang <b>'+esc(byId[id].title)+'</b></div>');
    else if(S.open)greet();}
}
function detach(){if(btn){btn.style.display='none';panel.classList.remove('on');btn.classList.remove('on');S.open=false;}}
document.addEventListener('t8settings',function(){if(!S.id)return;if(T8SET.get('tutor')==='off')detach();else if(btn&&location.hash.match(/#\/(bai|sach)\//))btn.style.display='';});
window.T8TUTOR={attach:attach,detach:detach,ask:function(t){if(!S.open)toggle();user(esc(t));answer(t);},get state(){return S;}};
})();
