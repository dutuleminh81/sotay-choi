
'use strict';
const $=s=>document.querySelector(s);
const fmt=n=>Math.round(n||0).toLocaleString('vi-VN');
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const norm=s=>String(s??'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/[^a-z0-9% ]/g,' ').replace(/\s+/g,' ').trim();
const R=Math.round;

/* ---------- Thông số chung ---------- */
const PDEF={lcs:2530000,v1:5310000,v2:4730000,v3:4140000,v4:3700000,bhxh:8,bhyt:1.5,bhtn:1,tran:20,chuan:17,tuan:52,hsvuot:1.5,thue:1,udMien:1,giamtru:15500000,phuthuoc:6200000};
const PLAB={lcs:'Lương cơ sở (đ/tháng)',v1:'Lương tối thiểu vùng I (đ)',v2:'Lương tối thiểu vùng II (đ)',v3:'Lương tối thiểu vùng III (đ)',v4:'Lương tối thiểu vùng IV (đ)',
 bhxh:'BHXH người lao động (%)',bhyt:'BHYT người lao động (%)',bhtn:'BHTN người lao động (%)',tran:'Trần đóng BHXH/BHYT/BHTN (× mức cơ sở)',
 chuan:'Định mức tiết/tuần mặc định',tuan:'Số tuần/năm quy đổi tiền 1 tiết',hsvuot:'Hệ số tiền dạy vượt giờ (× tiền 1 tiết)',thue:'Tính thuế TNCN (1 = có, 0 = không)',udMien:'Phụ cấp ưu đãi nghề miễn thuế (1 = có, 0 = không)',giamtru:'Giảm trừ bản thân (đ/tháng)',phuthuoc:'Giảm trừ mỗi người phụ thuộc (đ/tháng)'};
const BRK=[[10e6,.05],[30e6,.10],[60e6,.20],[100e6,.30],[Infinity,.35]];
const BANG={'A0':[2.10,2.41,2.72,3.03,3.34,3.65,3.96,4.27,4.58,4.89],'A1':[2.34,2.67,3.00,3.33,3.66,3.99,4.32,4.65,4.98],
 'A2.1':[4.40,4.74,5.08,5.42,5.76,6.10,6.44,6.78],'A2.2':[4.00,4.34,4.68,5.02,5.36,5.70,6.04,6.38]};
const UDS=[0,25,30,35,40,45,50];
let P=Object.assign({},PDEF,JSON.parse(localStorage.getItem('lg_p')||'{}'));
let T=JSON.parse(localStorage.getItem('lg_t')||'[]');
const save=()=>{localStorage.setItem('lg_t',JSON.stringify(T));localStorage.setItem('lg_p',JSON.stringify(P))};
const newP=()=>({name:'',bang:'A1',bac:1,heso:2.34,ud:40,tn:0,vk:0,cv:0,bl:0,kv:0,vung:1,pt:0,bhxh:1,bhyt:1,bhtn:1,bs:0,tv:0,chuan:''});

/* ---------- Tính lương ---------- */
function calc(t,Q=P){
 const L=Q.lcs,n=x=>+x||0;
 const base=R(n(t.heso)*L),cv=R(n(t.cv)*L),bl=R(n(t.bl)*L),kv=R(n(t.kv)*L),bs=R(n(t.bs));
 const vk=R(n(t.vk)/100*(base+cv)),tn=R(n(t.tn)/100*(base+cv+vk)),ud=R(n(t.ud)/100*(base+cv+vk));
 const luongTT=base+cv+bl+vk+tn+ud+kv,chuan=n(t.chuan)||Q.chuan;
 const tien1=chuan>0?luongTT*12/(chuan*Q.tuan):0,tv=R(n(t.tv)*tien1*Q.hsvuot);
 const total=luongTT+tv+bs;
 const bhBase=base+cv+bl+vk+tn+kv;
 const bhA=Math.min(bhBase,Q.tran*L),vmin=Q['v'+(t.vung||1)]||Q.v1,bhT=Math.min(bhBase,Q.tran*vmin);
 const bhxh=+t.bhxh?R(bhA*Q.bhxh/100):0,bhyt=+t.bhyt?R(bhA*Q.bhyt/100):0,bhtn=+t.bhtn?R(bhT*Q.bhtn/100):0;
 let ct=Math.max(0,total-(+Q.udMien?ud:0)-bhxh-bhyt-bhtn-Q.giamtru-n(t.pt)*Q.phuthuoc),thue=0,prev=0;
 if(+Q.thue)for(const[hi,r]of BRK){if(ct<=prev)break;thue+=(Math.min(ct,hi)-prev)*r;prev=hi}
 thue=R(thue);const ktru=bhxh+bhyt+bhtn+thue;
 return{base,cv,bl,vk,tn,ud,kv,bs,tv,tien1,chuan,total,bhBase,bhA,bhT,bhxh,bhyt,bhtn,ct:+Q.thue?ct:0,thue,ktru,net:total-ktru};
}
const tnFromYears=y=>y>=5?5+(y-5):0;

/* ---------- Tabs ---------- */
function go(id){
 document.querySelectorAll('#tabs button').forEach(x=>x.classList.toggle('on',x.dataset.t===id));
 ['ds','tl','gm','sk','tp','nhap'].forEach(i=>$('#'+i).hidden=i!==id);scrollTo(0,0);
}
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>go(b.dataset.t));

/* ---------- Danh sách ---------- */
function render(){
 const q=norm($('#q').value);
 const rows=T.map((t,i)=>({t,i,c:calc(t)})).filter(r=>!q||norm(r.t.name).includes(q));
 $('#tb tbody').innerHTML=rows.map((r,j)=>`<tr><td>${j+1}</td><td>${esc(r.t.name)||'<i>(chưa đặt tên)</i>'}</td><td>${esc(r.t.heso)}</td><td>${esc(r.t.tn)}%</td><td>${fmt(r.c.total)}</td><td>${fmt(r.c.ktru)}</td><td><b>${fmt(r.c.net)}</b></td><td><button data-e="${r.i}">Sửa</button> <button class="danger" data-d="${r.i}">Xóa</button></td></tr>`).join('');
 $('#empty').hidden=T.length>0;
 const S=k=>rows.reduce((a,r)=>a+r.c[k],0);
 $('#sum').innerHTML=`<div>Số giáo viên<b>${rows.length}</b></div><div>Tổng thu nhập<b>${fmt(S('total'))}</b></div><div>Tổng khấu trừ<b>${fmt(S('ktru'))}</b></div><div>Tổng thực lĩnh<b>${fmt(S('net'))}</b></div>`;
}
$('#q').oninput=render;
$('#tb').onclick=e=>{
 const b=e.target.closest('button');if(!b)return;
 if(b.dataset.e!==undefined)load(+b.dataset.e);
 if(b.dataset.d!==undefined&&confirm('Xóa giáo viên này?')){T.splice(+b.dataset.d,1);save();render()}
};
$('#add').onclick=()=>{load(-1)};
$('#clr').onclick=()=>{if(T.length&&confirm('Xóa toàn bộ danh sách?')){T=[];save();render()}};

/* ---------- Tab Tính lương ---------- */
let cur=newP(),curI=-1;
$('[data-k=bang]').innerHTML='<option value="tay">Nhập hệ số tay</option>'+Object.keys(BANG).map(b=>`<option>${b}</option>`).join('');
$('[data-k=vung]').innerHTML=[1,2,3,4].map(v=>`<option value="${v}">Vùng ${'I'.repeat(v).replace('IIII','IV')} · ${fmt(P['v'+v])} đ</option>`).join('');
$('#udPre').innerHTML='<option value="">Chọn nhanh mức ưu đãi…</option>'+UDS.map(u=>`<option>${u}</option>`).join('');
function fillBac(){
 const t=BANG[cur.bang],sel=$('[data-k=bac]');
 sel.disabled=!t;sel.innerHTML=t?t.map((h,i)=>`<option value="${i+1}">Bậc ${i+1} · ${String(h).replace('.',',')}</option>`).join(''):'';
 $('[data-k=heso]').readOnly=!!t;
}
function load(i){
 curI=i;cur=i>=0?Object.assign(newP(),T[i]):newP();
 $('[data-k=vung]').innerHTML=[1,2,3,4].map(v=>`<option value="${v}">Vùng ${['I','II','III','IV'][v-1]} · ${fmt(P['v'+v])} đ</option>`).join('');
 fillForm();go('tl');
}
function fillForm(){
 fillBac();
 document.querySelectorAll('#tl [data-k]').forEach(el=>{el.value=cur[el.dataset.k]??''});
 document.querySelectorAll('#tl [data-c]').forEach(el=>el.checked=!!+cur[el.dataset.c]);
 $('#saveP').textContent=curI>=0?'Cập nhật danh sách':'Lưu vào danh sách';
 recalc();
}
function recalc(){
 const c=calc(cur);
 $('#heroNet').textContent=fmt(c.net);
 $('#heroWho').textContent=(cur.name?cur.name+' · ':'')+(BANG[cur.bang]?`Bảng ${cur.bang}, bậc ${cur.bac}`:'Hệ số nhập tay');
 const L=P.lcs;
 const r=(a,sub,b,cls='')=>`<tr class="${cls}"><td>${a}${sub?`<small>${sub}</small>`:''}</td><td>${fmt(b)} đ</td></tr>`;
 const rows=[r('Lương theo hệ số',`${fmt(L)} × ${String(cur.heso).replace('.',',')}`,c.base)];
 if(c.cv)rows.push(r('Phụ cấp chức vụ',`${fmt(L)} × ${cur.cv}`,c.cv));
 if(c.bl)rows.push(r('Chênh lệch bảo lưu',`${fmt(L)} × ${cur.bl}`,c.bl));
 if(c.vk)rows.push(r('Thâm niên vượt khung',`${cur.vk}% × ${fmt(c.base+c.cv)}`,c.vk));
 if(c.tn)rows.push(r('Thâm niên nhà giáo',`${cur.tn}% × ${fmt(c.base+c.cv+c.vk)}`,c.tn));
 if(c.ud)rows.push(r('Ưu đãi nghề',`${cur.ud}% × ${fmt(c.base+c.cv+c.vk)}`,c.ud));
 if(c.kv)rows.push(r('Phụ cấp khu vực',`${fmt(L)} × ${cur.kv}`,c.kv));
 if(c.tv)rows.push(r('Tiền dạy vượt giờ',`${cur.tv} tiết × ${fmt(c.tien1)} × ${P.hsvuot}`,c.tv));
 if(c.bs)rows.push(r('Khoản bổ sung','',c.bs));
 rows.push(r('Tổng thu nhập','',c.total,'t'));
 rows.push(r('BHXH · '+P.bhxh+'%','Căn cứ: '+fmt(c.bhA),c.bhxh,'m'),r('BHYT · '+P.bhyt+'%','Căn cứ: '+fmt(c.bhA),c.bhyt,'m'),r('BHTN · '+P.bhtn+'%','Căn cứ: '+fmt(c.bhT),c.bhtn,'m'),r('Thuế TNCN','Thu nhập tính thuế: '+fmt(c.ct),c.thue,'m'),r('Thực nhận','',c.net,'t'));
 $('#detail').innerHTML='<table>'+rows.join('')+'</table>';
 $('#hTot').textContent=fmt(c.total)+' đ';$('#hKt').textContent=fmt(c.ktru)+' đ';$('#hPct').textContent=c.total?(c.net/c.total*100).toFixed(1).replace('.',',')+'%':'—';
 const seg=[['Lương hệ số',c.base,'#6ee7b7'],['Thâm niên',c.tn+c.vk,'#34d399'],['Ưu đãi nghề',c.ud,'#fcd34d'],['Phụ cấp khác',c.cv+c.bl+c.kv,'#93c5fd'],['Dạy vượt/bổ sung',c.tv+c.bs,'#c4b5fd'],['Khấu trừ',c.ktru,'#f87171']];
 const sum=seg.reduce((a,x)=>a+x[1],0)||1;
 $('#stack').innerHTML=seg.map(x=>`<i style="width:${x[1]/sum*100}%;background:${x[2]}" title="${x[0]}"></i>`).join('');
 $('#legend').innerHTML=seg.filter(x=>x[1]).map(x=>`<span style="--c:${x[2]}">${x[0]} ${fmt(x[1])}</span>`).join('');
 $('#pBhxh').textContent=P.bhxh+'%';$('#pBhyt').textContent=P.bhyt+'%';$('#pBhtn').textContent=P.bhtn+'%';
 $('#basis').innerHTML=[
  `Lương cơ sở ${fmt(P.lcs)} đ; lương theo hệ số = lương cơ sở × hệ số.`,
  'Vượt khung = % × (lương hệ số + phụ cấp chức vụ). Thâm niên và ưu đãi nghề = % × (lương hệ số + phụ cấp chức vụ + vượt khung).',
  `Căn cứ BHXH/BHYT = lương hệ số + chức vụ + bảo lưu + vượt khung + thâm niên + khu vực, tối đa ${P.tran} × lương cơ sở (${fmt(P.tran*P.lcs)} đ). Ưu đãi nghề và dạy vượt giờ không tính bảo hiểm.`,
  `Căn cứ BHTN tối đa ${P.tran} × lương tối thiểu vùng (${fmt(c.bhT>=P.tran*(P['v'+(cur.vung||1)])?P.tran*P['v'+(cur.vung||1)]:c.bhT)} đ ở mức hiện tại).`,
  `Tiền 1 tiết = (lương + phụ cấp) × 12 ÷ (${c.chuan} tiết × ${P.tuan} tuần) = ${fmt(c.tien1)} đ; dạy vượt = số tiết × tiền 1 tiết × ${P.hsvuot}.`,
  `Thuế TNCN lũy tiến 5 bậc (5–35%); giảm trừ bản thân ${fmt(P.giamtru)} đ, mỗi người phụ thuộc ${fmt(P.phuthuoc)} đ. Phụ cấp ưu đãi nghề ${+P.udMien?'được':'không được'} coi là miễn thuế (chỉnh ở tab Thông số).`,
  'Mỗi khoản được làm tròn đến đồng. Đây là số ước tính tham khảo; số chi trả thực tế theo bảng lương của đơn vị.'
 ].map(x=>`<li>${x}</li>`).join('');
}
$('#tl').addEventListener('input',e=>{
 const k=e.target.dataset.k,c=e.target.dataset.c;
 if(c){cur[c]=e.target.checked?1:0;return recalc()}
 if(!k)return;
 if(e.target.type==='number')cur[k]=e.target.value===''?'':+e.target.value;else cur[k]=e.target.value;
 if(k==='bang'){if(BANG[cur.bang]){cur.bac=1;cur.heso=BANG[cur.bang][0]}fillBac();$('[data-k=bac]').value=cur.bac;$('[data-k=heso]').value=cur.heso}
 if(k==='bac'){cur.bac=+cur.bac;cur.heso=BANG[cur.bang][cur.bac-1];$('[data-k=heso]').value=cur.heso}
 recalc();
});
$('#udPre').onchange=e=>{if(e.target.value===''){return}cur.ud=+e.target.value;$('[data-k=ud]').value=cur.ud;e.target.value='';recalc()};
$('#yrs').oninput=()=>{$('#yrsRes').textContent='→ '+tnFromYears(parseFloat($('#yrs').value)||0)+'%'};
$('#yrsUse').onclick=()=>{cur.tn=tnFromYears(parseFloat($('#yrs').value)||0);$('[data-k=tn]').value=cur.tn;recalc()};
$('#saveP').onclick=()=>{curI>=0?T[curI]={...cur}:(T.push({...cur}),curI=T.length-1);save();render();go('ds')};
$('#newP').onclick=()=>load(-1);

/* ---------- Giải mã tiền lương ---------- */
$('#gGo').onclick=()=>{
 const net=+$('#gNet').value,tol=+$('#gTol').value||0,mn=Math.max(0,+$('#gMin').value||0),mx=Math.max(mn,+$('#gMax').value||0),vkMax=+$('#gVk').value||0,hs=parseFloat($('#gHs').value.replace(',','.'));
 if(!net)return alert('Nhập số tiền thực nhận');
 const tns=[];for(let i=mn;i<=mx;i++)if(i===0||i>=5)tns.push(i);
 const uds=$('#gKeep').checked||!$('#gUd').checked?[+cur.ud]:UDS;
 const out=[];
 for(const b of Object.keys(BANG))BANG[b].forEach((h,i)=>{
  if(!isNaN(hs)&&Math.abs(h-hs)>1e-6)return;
  const last=i===BANG[b].length-1,vks=$('#gVkOn').checked&&last?[0].concat(Array.from({length:Math.max(0,vkMax-4)},(_,k)=>k+5)):[0];
  for(const tn of tns)for(const ud of uds)for(const vk of vks){
   const c=calc({...cur,bang:b,bac:i+1,heso:h,tn,ud,vk}),d=Math.abs(c.net-net);
   if(d<=tol)out.push({b,bac:i+1,h,tn,ud,vk,net:c.net,d});
  }
 });
 out.sort((a,z)=>a.d-z.d);
 $('#gRes').innerHTML=out.length?'<tr><th>Bảng</th><th>Bậc</th><th>Hệ số</th><th>Thâm niên</th><th>Ưu đãi</th><th>Vượt khung</th><th>Thực nhận</th><th>Lệch</th><th></th></tr>'+out.slice(0,50).map((o,i)=>`<tr><td>${o.b}</td><td>${o.bac}</td><td>${o.h}</td><td>${o.tn}%</td><td>${o.ud}%</td><td>${o.vk}%</td><td>${fmt(o.net)}</td><td>${fmt(o.d)}</td><td><button data-u="${i}">Dùng</button></td></tr>`).join(''):'';
 $('#gEmpty').hidden=true;
 $('#gMsg').textContent=out.length?`Tìm thấy ${out.length} tổ hợp${out.length>50?' (hiện 50 đầu)':''}. Khớp số học chưa xác thực bảng lương thật.`:'Không có tổ hợp nào trong ngưỡng. Thử tăng “Chênh lệch cho phép” hoặc mở rộng khoảng thâm niên.';
 $('#gRes').onclick=e=>{const u=e.target.dataset.u;if(u===undefined)return;const o=out[u];curI=-1;Object.assign(cur,{bang:o.b,bac:o.bac,heso:o.h,tn:o.tn,ud:o.ud,vk:o.vk});fillForm();go('tl')};
};

/* ---------- So sánh kịch bản ---------- */
let SA=JSON.parse(localStorage.getItem('lg_sa')||'null'),SB=JSON.parse(localStorage.getItem('lg_sb')||'null');
const saveS=()=>{localStorage.setItem('lg_sa',JSON.stringify(SA));localStorage.setItem('lg_sb',JSON.stringify(SB))};
$('#skA').onclick=()=>{SA={...cur};saveS();renderSk()};
$('#skB').onclick=()=>{SB={...cur};saveS();renderSk()};
$('#skUp').onclick=()=>{
 if(!SA||!BANG[SA.bang])return alert('Cần lưu kịch bản A với bảng lương và bậc cụ thể (không phải hệ số nhập tay)');
 const t=BANG[SA.bang];if(SA.bac>=t.length)return alert('Đã ở bậc cuối');
 SB={...SA,bac:SA.bac+1,heso:t[SA.bac]};saveS();renderSk();
};
$('#skGo').onclick=()=>go('tl');
function renderSk(){
 const dsc=t=>t?`${t.name?t.name+' · ':''}${BANG[t.bang]?'Bảng '+t.bang+', bậc '+t.bac:'Hệ số '+t.heso} · thâm niên ${t.tn||0}% · ưu đãi ${t.ud}% → thực nhận ${fmt(calc(t).net)} đ`:'Chưa lưu thông số';
 $('#skAd').textContent=dsc(SA);$('#skBd').textContent=dsc(SB);$('#skE').hidden=!!(SA&&SB);
 if(!SA||!SB){$('#skT').innerHTML='';$('#skMsg').textContent=`Kịch bản A: ${SA?'đã lưu':'chưa lưu'} · Kịch bản B: ${SB?'đã lưu':'chưa lưu'}. Lưu cả A và B để xem chênh lệch.`;return}
 const a=calc(SA),b=calc(SB),it=[['Lương theo hệ số','base'],['Phụ cấp chức vụ','cv'],['Chênh lệch bảo lưu','bl'],['Thâm niên vượt khung','vk'],['Thâm niên nhà giáo','tn'],['Ưu đãi nghề','ud'],['Phụ cấp khu vực','kv'],['Dạy vượt giờ','tv'],['Khoản bổ sung','bs'],['Tổng thu nhập','total'],['BHXH','bhxh'],['BHYT','bhyt'],['BHTN','bhtn'],['Thuế TNCN','thue'],['Thực nhận','net']];
 $('#skT').innerHTML='<tr><th>Khoản</th><th>A</th><th>B</th><th>B − A</th></tr>'+it.map(([l,k])=>{const d=b[k]-a[k];return`<tr><td style="text-align:left">${l}</td><td>${fmt(a[k])}</td><td>${fmt(b[k])}</td><td style="color:${d>0?'#047857':d<0?'#b91c1c':'inherit'}">${d>0?'+':''}${fmt(d)}</td></tr>`}).join('');
 $('#skMsg').textContent='';
}

/* ---------- Thông số ---------- */
function renderParams(){$('#params').innerHTML=Object.keys(PDEF).map(k=>`<label>${PLAB[k]}<input type="number" step="any" data-p="${k}" value="${P[k]}"></label>`).join('')}
$('#params').oninput=e=>{const k=e.target.dataset.p;if(k&&e.target.value!==''){P[k]=+e.target.value;save();render();recalc()}};
$('#rst').onclick=()=>{P={...PDEF};save();renderParams();render();load(-1);go('tl');renderSk();recalc()};

/* ---------- Xuất Excel / mẫu ---------- */
$('#exp').onclick=()=>{
 if(!T.length)return alert('Danh sách trống');
 const H=['STT','Họ tên','Hệ số','Lương hệ số','PC chức vụ','Bảo lưu','Vượt khung','Thâm niên','Ưu đãi','Khu vực','Dạy vượt giờ','Bổ sung','Tổng thu nhập','BHXH','BHYT','BHTN','Thuế TNCN','Thực lĩnh'];
 const rows=T.map((t,i)=>{const c=calc(t);return[i+1,t.name,+t.heso,c.base,c.cv,c.bl,c.vk,c.tn,c.ud,c.kv,c.tv,c.bs,c.total,c.bhxh,c.bhyt,c.bhtn,c.thue,c.net]});
 const ws=XLSX.utils.aoa_to_sheet([H,...rows]);ws['!cols']=H.map((h,i)=>({wch:i==1?24:14}));
 const wb=XLSX.utils.book_new();XLSX.utils.book_append_sheet(wb,ws,'Bang luong');XLSX.writeFile(wb,'bang-luong-giao-vien.xlsx');
};
$('#tpl').onclick=()=>{
 const ws=XLSX.utils.aoa_to_sheet([FLD.map(f=>f.l),['Nguyễn Văn A',4.32,40,18,'',0,0,0,0,0,0,10,17,1],['Trần Thị B',2.67,40,5,'',0,0,0,0,0,0,0,17,1]]);
 const wb=XLSX.utils.book_new();XLSX.utils.book_append_sheet(wb,ws,'DanhSach');XLSX.writeFile(wb,'mau-danh-sach-giao-vien.xlsx');
};

/* ---------- Trường nhập file ---------- */
const FLD=[
 {k:'name',l:'Họ và tên',t:'text',syn:['ho va ten','ho ten','ten giao vien','giao vien','ten','hoten']},
 {k:'heso',l:'Hệ số lương',t:'num',d:2.34,syn:['he so luong','he so','heso','hs luong']},
 {k:'ud',l:'Ưu đãi nghề (%)',t:'num',d:40,syn:['uu dai','uu dai nghe','ud']},
 {k:'tn',l:'Thâm niên (%)',t:'num',d:'',syn:['tham nien %','tham nien nha giao','tham nien (%)','tham nien','tn']},
 {k:'nam',l:'Số năm giảng dạy',t:'num',d:'',syn:['so nam','nam giang day','nam cong tac','nam']},
 {k:'vk',l:'Vượt khung (%)',t:'num',d:0,syn:['vuot khung','pc vuot khung','vk']},
 {k:'cv',l:'Hệ số phụ cấp chức vụ',t:'num',d:0,syn:['phu cap chuc vu','chuc vu','pccv','hs chuc vu']},
 {k:'bl',l:'Hệ số bảo lưu',t:'num',d:0,syn:['bao luu','chenh lech bao luu']},
 {k:'kv',l:'Hệ số phụ cấp khu vực',t:'num',d:0,syn:['khu vuc','phu cap khu vuc','pckv']},
 {k:'pt',l:'Số người phụ thuộc',t:'num',d:0,syn:['phu thuoc','nguoi phu thuoc']},
 {k:'bs',l:'Khoản bổ sung (đ)',t:'num',d:0,syn:['bo sung','khoan bo sung','phu cap khac','thu nhap khac','khac']},
 {k:'tv',l:'Số tiết dạy vượt trong tháng',t:'num',d:0,syn:['tiet vuot','vuot gio','day vuot','day them','so tiet']},
 {k:'chuan',l:'Định mức tiết/tuần',t:'num',d:'',syn:['dinh muc','tiet chuan','chuan']},
 {k:'bh',l:'Đóng bảo hiểm (1/0)',t:'num',d:1,syn:['dong bh','bao hiem','bh']}
];

/* ---------- Nhập file → bảng 2 chiều ---------- */
let GRID=[];
const msg=t=>$('#msg').textContent=t||'';
$('#file').onchange=async e=>{
 const f=e.target.files[0];if(!f)return;msg('Đang đọc file…');$('#map').hidden=true;
 try{
  const ext=f.name.split('.').pop().toLowerCase(),buf=await f.arrayBuffer();
  if(['xlsx','xls','csv'].includes(ext)){
   const wb=XLSX.read(ext==='csv'?new TextDecoder().decode(buf):buf,{type:ext==='csv'?'string':'array'});
   GRID=XLSX.utils.sheet_to_json(wb.Sheets[wb.SheetNames[0]],{header:1,defval:'',raw:true});
  }else if(ext==='docx')GRID=await readDocx(buf);
  else if(ext==='pdf')GRID=await readPdf(buf);
  else throw new Error('Định dạng chưa hỗ trợ (.doc cũ: hãy lưu thành .docx)');
  GRID=GRID.map(r=>r.map(c=>String(c??'').trim())).filter(r=>r.some(c=>c));
  if(GRID.length<2)throw new Error('Không tìm thấy bảng dữ liệu trong file');
  showMap();
 }catch(err){msg('Lỗi: '+err.message)}
 e.target.value='';
};
async function readDocx(buf){
 const {value}=await mammoth.convertToHtml({arrayBuffer:buf});
 const d=new DOMParser().parseFromString(value,'text/html');
 const tabs=[...d.querySelectorAll('table')].sort((a,b)=>b.rows.length-a.rows.length);
 if(tabs.length)return[...tabs[0].rows].map(r=>[...r.cells].map(c=>c.textContent));
 return[...d.querySelectorAll('p')].map(p=>p.textContent.split(/\t|\s{2,}/));
}
async function readPdf(buf){
 pdfjsLib.GlobalWorkerOptions.workerSrc='vendor/pdf.worker.min.js';
 const pdf=await pdfjsLib.getDocument({data:buf}).promise,out=[];
 for(let p=1;p<=pdf.numPages;p++){
  const tc=await(await pdf.getPage(p)).getTextContent(),lines=[];
  tc.items.filter(i=>i.str.trim()).forEach(i=>{
   const y=i.transform[5],x=i.transform[4];
   let L=lines.find(l=>Math.abs(l.y-y)<3);if(!L)lines.push(L={y,it:[]});L.it.push({x,w:i.width,s:i.str});
  });
  lines.sort((a,b)=>b.y-a.y).forEach(L=>{
   L.it.sort((a,b)=>a.x-b.x);const cells=[];let end=null;
   L.it.forEach(i=>{
    if(end!==null&&i.x-end<8&&cells.length)cells[cells.length-1]+=(i.x-end>1?' ':'')+i.s;else cells.push(i.s);
    end=i.x+i.w;
   });
   out.push(cells);
  });
 }
 return out;
}
function parseNum(v){
 if(typeof v==='number')return v;
 let s=String(v??'').replace(/[^\d.,\-]/g,'');if(!s||s==='-')return '';
 const c=s.includes(','),d=s.includes('.');
 if(c&&d){const dec=s.lastIndexOf(',')>s.lastIndexOf('.')?',':'.';s=dec===','?s.replace(/\./g,'').replace(',','.'):s.replace(/,/g,'')}
 else if(c)s=/^-?\d{1,3}(,\d{3})+$/.test(s)?s.replace(/,/g,''):s.replace(',','.');
 else if(d&&/^-?\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,'');
 const n=parseFloat(s);return isNaN(n)?'':n;
}
function guessCols(h){
 const used=new Set(),m={};
 FLD.forEach(f=>{
  let best=-1,sc=0;
  h.forEach((c,i)=>{if(used.has(i))return;const n=norm(c);if(!n)return;
   f.syn.forEach(sy=>{const s=n===sy?100+sy.length:(n.includes(sy)?sy.length:0);if(s>sc){sc=s;best=i}})});
  if(best>=0){m[f.k]=best;used.add(best)}
 });
 return m;
}
let HR=0;
function showMap(){
 const guess=GRID.findIndex(r=>Object.keys(guessCols(r)).length>=2);
 HR=Math.max(0,guess);
 $('#hdr').innerHTML=GRID.slice(0,15).map((r,i)=>`<option value="${i}">Hàng ${i+1}: ${esc(r.slice(0,3).join(' | '))}</option>`).join('');
 $('#hdr').value=HR;$('#map').hidden=false;remap();
}
$('#hdr').onchange=()=>{HR=+$('#hdr').value;remap()};
function remap(){
 const h=GRID[HR],g=guessCols(h);
 $('#mapsel').innerHTML=FLD.map(f=>`<label>${f.l.replace(/ \(.*\)/,'')}<select data-m="${f.k}"><option value="-1">— bỏ qua —</option>${h.map((c,i)=>`<option value="${i}" ${g[f.k]===i?'selected':''}>${esc(c)||'Cột '+(i+1)}</option>`).join('')}</select></label>`).join('');
 preview();
}
$('#mapsel').onchange=preview;
const curMap=()=>Object.fromEntries([...document.querySelectorAll('#mapsel select')].map(s=>[s.dataset.m,+s.value]));
function build(){
 const m=curMap();
 return GRID.slice(HR+1).map(r=>{
  const o={};
  FLD.forEach(f=>{const i=m[f.k],raw=i>=0?r[i]:'';
   o[f.k]=f.t==='num'?(raw===''||raw==null?f.d:parseNum(raw)):String(raw||'').trim()});
  const p=newP();Object.assign(p,{name:o.name,bang:'tay',heso:o.heso===''?2.34:o.heso,ud:o.ud===''?40:o.ud,vk:o.vk||0,cv:o.cv||0,bl:o.bl||0,kv:o.kv||0,pt:o.pt||0,bs:o.bs||0,tv:o.tv||0,chuan:o.chuan});
  p.tn=o.tn!==''?o.tn:(o.nam!==''?tnFromYears(o.nam):0);
  if(+o.bh===0)p.bhxh=p.bhyt=p.bhtn=0;
  return p;
 }).filter(o=>o.name&&!/^(stt|cộng|tổng)/i.test(o.name)&&!/^\d+$/.test(o.name));
}
function preview(){
 const rows=build().slice(0,8);
 $('#prev').innerHTML=`<tr>${FLD.map(f=>`<th>${f.l.replace(/ \(.*\)/,'')}</th>`).join('')}</tr>`+rows.map(o=>`<tr>${FLD.map(f=>`<td>${esc(f.k==='bh'?(+o.bhxh?1:0):f.k==='nam'?'':o[f.k])}</td>`).join('')}</tr>`).join('');
 msg(`Sẽ nhập ${build().length} giáo viên (xem trước 8 dòng đầu).`);
}
$('#doimp').onclick=()=>{
 const rows=build();if(!rows.length)return alert('Không có dòng hợp lệ. Hãy kiểm tra cột “Họ và tên”.');
 T=$('#repl').checked?rows:T.concat(rows);save();render();
 $('#map').hidden=true;msg('Đã nhập '+rows.length+' giáo viên.');
 go('ds');
};

renderParams();render();load(-1);go('tl');renderSk();
if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js');

$('#gSample').onclick=()=>{$('#gNet').value=calc({...newP(),bang:'A1',bac:7,heso:4.32,tn:18}).net;$('#gMin').value=0;$('#gMax').value=40;$('#gTol').value=0;$('#gGo').click()};

const scMsg=t=>$('#scMsg').textContent=t;
$('#scSave').onclick=()=>{try{localStorage.setItem('lg_cur',JSON.stringify(cur));scMsg('Đã lưu thông số trên thiết bị này.')}catch(e){scMsg('Không lưu được: '+e.message)}};
$('#scOpen').onclick=()=>{const v=localStorage.getItem('lg_cur');if(!v)return scMsg('Chưa có bản đã lưu.');curI=-1;cur=Object.assign(newP(),JSON.parse(v));fillForm();scMsg('Đã mở bản đã lưu.')};
$('#scDel').onclick=()=>{localStorage.removeItem('lg_cur');scMsg('Đã xóa bản đã lưu.')};
$('#scExp').onclick=()=>{const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({loai:'luong-nha-giao',thongso:cur},null,1)],{type:'application/json'}));a.download='kich-ban-luong.json';a.click()};
$('#scImp').onclick=()=>$('#scFile').click();
$('#scFile').onchange=async e=>{const f=e.target.files[0];if(!f)return;try{const j=JSON.parse(await f.text());curI=-1;cur=Object.assign(newP(),j.thongso||j);fillForm();scMsg('Đã nhập kịch bản từ tệp.')}catch(err){scMsg('Tệp không hợp lệ.')}e.target.value=''};
$('#print').onclick=()=>print();
$('#sample').onclick=()=>{curI=-1;cur=Object.assign(newP(),{bang:'A1',bac:7,heso:4.32,tn:18,ud:40});fillForm()};
$('#goImp').onclick=()=>go('nhap');
const now=new Date(),pad=n=>String(n).padStart(2,'0');
$('#upd').textContent='Cập nhật · '+pad(now.getDate())+'/'+pad(now.getMonth()+1)+'/'+now.getFullYear();
$('#month').value=now.getFullYear()+'-'+pad(now.getMonth()+1);
$('#sm').textContent=pad(now.getMonth()+1)+'/'+now.getFullYear();
$('#month').oninput=()=>{const[v,m]=($('#month').value||'').split('-');if(v)$('#sm').textContent=m+'/'+v};
