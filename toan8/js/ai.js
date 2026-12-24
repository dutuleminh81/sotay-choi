/* Gia sư AI dùng Google Gemini, với khóa API do người dùng tự nhập.
   Khóa chỉ lưu trong localStorage của trình duyệt trên máy đó, không nằm trong mã nguồn.
   Trang gọi thẳng tới Google (generativelanguage.googleapis.com); không qua máy chủ nào khác. */
(function(){
'use strict';
var KEY=window.THT?THT.geminiKey:'toan8.v2.gemini';
var API='https://generativelanguage.googleapis.com/v1beta/';
var DEF_MODEL='gemini-flash-latest';
var MODELS=[['gemini-flash-latest','Gemini Flash (bản mới nhất, khuyên dùng)'],['gemini-flash-lite-latest','Gemini Flash-Lite (nhanh, tiết kiệm)'],['gemini-3.8-flash','gemini-3.8-flash'],['gemini-3.5-flash-lite','gemini-3.5-flash-lite'],['gemini-3.1-pro-preview','gemini-3.1-pro-preview (mạnh, chậm hơn)']];
var cfg=load();
function load(){var c={};try{c=JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){}return {key:c.key||'',model:c.model||DEF_MODEL,on:c.on!==false};}
function save(){try{if(cfg.key)localStorage.setItem(KEY,JSON.stringify(cfg));else localStorage.removeItem(KEY);}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function ready(){return !!(cfg.key&&cfg.on&&(navigator.onLine!==false));}
function mask(k){return k?k.slice(0,4)+'…'+k.slice(-4):'';}

function errText(st,j){
  var m=(j&&j.error&&j.error.message)||'';
  if(st===400&&/API key/i.test(m))return 'Khóa API không hợp lệ. Thầy/cô kiểm tra lại khóa trong ⚙ Tùy chỉnh.';
  if(st===403)return 'Khóa API không có quyền dùng Gemini (hoặc đã bị chặn). '+m;
  if(st===404)return 'Không tìm thấy mô hình “'+cfg.model+'”. Hãy bấm “Thử khóa” trong ⚙ Tùy chỉnh để chọn mô hình khác.';
  if(st===429)return 'Đã dùng hết hạn mức của khóa API trong lúc này. Đợi một lát rồi hỏi lại.';
  if(st>=500)return 'Máy chủ Gemini đang bận. Thử lại sau ít phút.';
  return 'Lỗi '+st+(m?': '+m:'');
}
function req(path,body,signal){
  return fetch(API+path,{method:body?'POST':'GET',headers:Object.assign({'x-goog-api-key':cfg.key},body?{'Content-Type':'application/json'}:{}),body:body?JSON.stringify(body):undefined,signal:signal})
    .then(function(r){return r.json().catch(function(){return {};}).then(function(j){if(!r.ok){var e=new Error(errText(r.status,j));e.status=r.status;throw e;}return j;});},
          function(e){if(e&&e.name==='AbortError')throw e;throw new Error('Không kết nối được tới Gemini (kiểm tra mạng).');});
}
/* history: [{role:'user'|'model',text}] */
function ask(system,history,signal){
  var body={system_instruction:{parts:[{text:system}]},
    contents:history.map(function(h){return {role:h.role,parts:[{text:h.text}]};}),
    generationConfig:{temperature:.4,maxOutputTokens:2048}};
  return req('models/'+encodeURIComponent(cfg.model)+':generateContent',body,signal).then(function(j){
    var c=j.candidates&&j.candidates[0];
    if(!c){var br=j.promptFeedback&&j.promptFeedback.blockReason;throw new Error(br?'Gemini từ chối trả lời câu này ('+br+').':'Gemini không trả lời.');}
    var t=(c.content&&c.content.parts||[]).map(function(p){return p.thought?'':(p.text||'');}).join('').trim();
    if(!t)throw new Error(c.finishReason==='MAX_TOKENS'?'Câu trả lời quá dài, em hỏi ngắn hơn nhé.':'Gemini không trả lời ('+(c.finishReason||'?')+').');
    return t;
  });
}
function listModels(){
  return req('models?pageSize=200').then(function(j){
    return (j.models||[]).filter(function(m){return /gemini/i.test(m.name)&&(m.supportedGenerationMethods||[]).indexOf('generateContent')>=0&&!/embedding|image|tts|audio|live/i.test(m.name);})
      .map(function(m){return [m.name.replace(/^models\//,''),m.displayName||m.name];});
  });
}

/* Markdown gọn → HTML, giữ nguyên công thức $...$ cho KaTeX */
function md(s){
  var keep=[];s=String(s).replace(/\$\$[\s\S]+?\$\$|\\\[[\s\S]+?\\\]|\\\([\s\S]+?\\\)|\$[^$\n]+?\$/g,function(m){
    if(m.slice(0,2)==='\\[')m='$$'+m.slice(2,-2)+'$$';else if(m.slice(0,2)==='\\(')m='$'+m.slice(2,-2)+'$';
    keep.push(m);return '\u0000'+(keep.length-1)+'\u0000';});
  s=esc(s);
  var lines=s.split(/\n/),out=[],list=null;
  function close(){if(list){out.push('</'+list+'>');list=null;}}
  lines.forEach(function(l){
    var m;
    if(m=l.match(/^\s*[-*•]\s+(.*)/)){if(list!=='ul'){close();out.push('<ul>');list='ul';}out.push('<li>'+inl(m[1])+'</li>');}
    else if(m=l.match(/^\s*\d+[.)]\s+(.*)/)){if(list!=='ol'){close();out.push('<ol>');list='ol';}out.push('<li>'+inl(m[1])+'</li>');}
    else if(m=l.match(/^\s*#{1,4}\s+(.*)/)){close();out.push('<p><b>'+inl(m[1])+'</b></p>');}
    else if(!l.trim()){close();}
    else{close();out.push('<p>'+inl(l)+'</p>');}
  });
  close();
  return out.join('').replace(/\u0000(\d+)\u0000/g,function(_,i){return esc(keep[+i]);});
  function inl(t){return t.replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(^|[^*])\*([^*\s][^*]*)\*/g,'$1<i>$2</i>').replace(/`([^`]+)`/g,'<code>$1</code>');}
}

/* ---------- phần trong hộp Tùy chỉnh ---------- */
function settingsHTML(){
  var opts=MODELS.slice();if(!opts.some(function(o){return o[0]===cfg.model;}))opts.unshift([cfg.model,cfg.model]);
  return '<div class="ts-row ts-ai"><div class="ts-l">🤖 Gia sư AI (Google Gemini)</div>'
   +'<p class="ts-note">Nhập khóa API Gemini để gia sư trả lời được mọi câu hỏi Toán bằng AI. Khóa <b>chỉ lưu trên máy này</b>, không gửi đi đâu ngoài Google. Lấy khóa tại <a href="https://aistudio.google.com/apikey" target="_blank" rel="noopener">aistudio.google.com/apikey</a>. Khi chưa có khóa hoặc mất mạng, gia sư có sẵn vẫn chạy như bình thường.</p>'
   +'<div class="ts-aik"><input type="password" class="ai-key" placeholder="Dán khóa API Gemini vào đây" autocomplete="off" spellcheck="false" value="'+esc(cfg.key)+'"><button class="ai-eye" title="Hiện/ẩn khóa">👁</button></div>'
   +'<div class="ts-aik"><label>Mô hình <select class="ai-model">'+opts.map(function(o){return '<option value="'+esc(o[0])+'"'+(o[0]===cfg.model?' selected':'')+'>'+esc(o[1])+'</option>';}).join('')+'</select></label></div>'
   +'<div class="ts-o"><button class="ai-save pri-b">💾 Lưu khóa</button><button class="ai-test">✔ Thử khóa</button><button class="ai-del">🗑 Xóa khóa</button>'
   +'<button data-ai-on="1" class="'+(cfg.on?'on':'')+'">AI: Bật</button><button data-ai-on="0" class="'+(cfg.on?'':'on')+'">AI: Tắt</button></div>'
   +'<div class="ai-msg ts-note">'+(cfg.key?'Đã lưu khóa '+esc(mask(cfg.key))+'.':'Chưa có khóa.')+'</div>'
   +'<p class="ts-note">⚠️ Máy dùng chung (phòng máy) thì nên bấm “Xóa khóa” sau khi dùng. Mỗi câu hỏi gửi kèm nội dung bài đang học cho Google để AI trả lời đúng bài; không gửi tên hay thông tin học sinh.</p></div>';
}
function bind(root){
  var box=root.querySelector('.ts-ai');if(!box)return;
  var inp=box.querySelector('.ai-key'),sel=box.querySelector('.ai-model'),msg=box.querySelector('.ai-msg');
  function say(t,ok){msg.innerHTML=t;msg.style.color=ok===false?'#c8372d':ok?'#16855b':'';}
  function take(){cfg.key=inp.value.trim();cfg.model=sel.value||DEF_MODEL;}
  box.querySelector('.ai-eye').onclick=function(){inp.type=inp.type==='password'?'text':'password';};
  sel.onchange=function(){cfg.model=sel.value;if(cfg.key)save();};
  box.querySelector('.ai-save').onclick=function(){take();save();say(cfg.key?'Đã lưu khóa '+esc(mask(cfg.key))+'. Gia sư sẽ dùng AI cho câu hỏi tự gõ.':'Ô khóa đang trống nên chưa lưu gì.',!!cfg.key);};
  box.querySelector('.ai-del').onclick=function(){cfg.key='';inp.value='';save();say('Đã xóa khóa khỏi máy này.',true);};
  box.querySelector('.ai-test').onclick=function(){take();if(!cfg.key){say('Chưa nhập khóa.',false);return;}say('Đang thử…');
    listModels().then(function(ms){save();
      if(ms.length){var cur=cfg.model;var al=MODELS.filter(function(o){return /latest$/.test(o[0]);});var all=al.concat(ms.filter(function(m){return !al.some(function(a){return a[0]===m[0];});}));
        sel.innerHTML=all.map(function(o){return '<option value="'+esc(o[0])+'"'+(o[0]===cur?' selected':'')+'>'+esc(o[1]+(o[1]!==o[0]?' ('+o[0]+')':''))+'</option>';}).join('');
        if(!all.some(function(o){return o[0]===cur;})){sel.value=DEF_MODEL;cfg.model=DEF_MODEL;save();}}
      return ask('Trả lời đúng một từ.',[{role:'user',text:'Nói "OK".'}]);
    }).then(function(){say('✅ Khóa dùng được với mô hình '+esc(cfg.model)+'. Đã lưu.',true);},function(e){say('❌ '+esc(e.message),false);});};
  box.querySelectorAll('[data-ai-on]').forEach(function(b){b.onclick=function(){cfg.on=b.dataset.aiOn==='1';save();box.querySelectorAll('[data-ai-on]').forEach(function(x){x.classList.toggle('on',x===b);});try{document.dispatchEvent(new CustomEvent('t8ai'));}catch(e){}};});
}
window.T8AI={ready:ready,ask:ask,md:md,settingsHTML:settingsHTML,bind:bind,get model(){return cfg.model;},hasKey:function(){return !!cfg.key;}};
})();
