'use strict';
const $=s=>document.querySelector(s);
const fmt=n=>Math.round(n||0).toLocaleString('vi-VN');
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const norm=s=>String(s??'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/[^a-z0-9% ]/g,' ').replace(/\s+/g,' ').trim();

/* ---------- Thông số chung ---------- */
const PDEF={lcs:2340000,uudai:30,bhxh:8,bhyt:1.5,bhtn:1,tran:20,chuan:17,tuan:52,hsvuot:1.5,thue:1,giamtru:15500000,phuthuoc:6200000};
const PLAB={
 lcs:['Lương cơ sở (đ/tháng)'],uudai:['Phụ cấp ưu đãi nhà giáo (%)'],bhxh:['BHXH người lao động (%)'],bhyt:['BHYT người lao động (%)'],bhtn:['BHTN người lao động (%)'],
 tran:['Trần đóng BH (× lương cơ sở)'],chuan:['Định mức tiết/tuần mặc định'],tuan:['Số tuần/năm quy đổi tiền 1 tiết'],hsvuot:['Hệ số tiền dạy thêm giờ (× tiền 1 tiết)'],
 thue:['Tính thuế TNCN (1 = có, 0 = không)'],giamtru:['Giảm trừ bản thân (đ/tháng)'],phuthuoc:['Giảm trừ mỗi người phụ thuộc (đ/tháng)']};
const BRK=[[10e6,.05],[30e6,.10],[60e6,.20],[100e6,.30],[Infinity,.35]]; // thuế lũy tiến từng phần (tháng)
let P=Object.assign({},PDEF,JSON.parse(localStorage.getItem('lg_p')||'{}'));

/* ---------- Trường dữ liệu giáo viên ---------- */
const FLD=[
 {k:'name',l:'Họ và tên',t:'text',syn:['ho va ten','ho ten','ten giao vien','giao vien','ten','hoten']},
 {k:'heso',l:'Hệ số lương',t:'num',d:2.34,syn:['he so luong','he so','heso','hs luong']},
 {k:'vuotkhung',l:'Vượt khung (%)',t:'num',d:0,syn:['vuot khung','pc vuot khung','vk']},
 {k:'chucvu',l:'Hệ số phụ cấp chức vụ',t:'num',d:0,syn:['phu cap chuc vu','chuc vu','pccv','hs chuc vu']},
 {k:'nam',l:'Số năm giảng dạy (thâm niên)',t:'num',d:0,syn:['tham nien','so nam','nam giang day','nam cong tac','nam']},
 {k:'khac',l:'Phụ cấp/thu nhập khác (đ)',t:'num',d:0,syn:['phu cap khac','thu nhap khac','khac','kiem nhiem']},
 {k:'chuan',l:'Định mức tiết/tuần (để trống = mặc định)',t:'num',d:'',syn:['dinh muc','tiet chuan','chuan']},
 {k:'tietVuot',l:'Số tiết dạy vượt trong tháng',t:'num',d:0,syn:['tiet vuot','vuot gio','day vuot','day them','so tiet']},
 {k:'phuthuoc',l:'Số người phụ thuộc',t:'num',d:0,syn:['phu thuoc','nguoi phu thuoc']},
 {k:'bh',l:'Đóng BHXH/BHYT/BHTN (1 = có, 0 = không)',t:'num',d:1,syn:['dong bh','bao hiem','bh']}
];
let T=JSON.parse(localStorage.getItem('lg_t')||'[]');
const save=()=>{localStorage.setItem('lg_t',JSON.stringify(T));localStorage.setItem('lg_p',JSON.stringify(P))};

/* ---------- Tính lương ---------- */
function calc(t){
 const L=P.lcs,n=+t.nam||0;
 const base=(+t.heso||0)*L, cv=(+t.chucvu||0)*L;
 const vk=(+t.vuotkhung||0)/100*(base+cv);
 const tnPct=n>=5?5+(n-5):0;
 const tn=tnPct/100*(base+cv+vk);
 const ud=P.uudai/100*(base+cv+vk);
 const luongTT=base+cv+vk+tn+ud;
 const chuan=+t.chuan||P.chuan;
 const tien1=chuan>0?luongTT*12/(chuan*P.tuan):0;
 const vuot=(+t.tietVuot||0)*tien1*P.hsvuot;
 const khac=+t.khac||0;
 const gross=luongTT+vuot+khac;
 const bhOn=+t.bh!==0;
 const bhBase=Math.min(base+cv+vk+tn,P.tran*L);
 const bhxh=bhOn?bhBase*P.bhxh/100:0,bhyt=bhOn?bhBase*P.bhyt/100:0,bhtn=bhOn?bhBase*P.bhtn/100:0;
 let thue=0;
 if(+P.thue){
  let ct=gross-bhxh-bhyt-bhtn-P.giamtru-(+t.phuthuoc||0)*P.phuthuoc,prev=0;
  for(const [hi,r] of BRK){if(ct<=prev)break;thue+=(Math.min(ct,hi)-prev)*r;prev=hi}
 }
 const ktru=bhxh+bhyt+bhtn+thue;
 return{base,cv,vk,tnPct,tn,ud,luongTT,tien1,vuot,khac,gross,bhxh,bhyt,bhtn,thue,ktru,net:gross-ktru};
}

/* ---------- Giao diện danh sách ---------- */
function render(){
 const q=norm($('#q').value);
 const rows=T.map((t,i)=>({t,i,c:calc(t)})).filter(r=>!q||norm(r.t.name).includes(q));
 $('#tb tbody').innerHTML=rows.map((r,j)=>`<tr data-i="${r.i}"><td>${j+1}</td><td>${esc(r.t.name)||'<i>(chưa đặt tên)</i>'}</td><td>${esc(r.t.heso)}</td><td>${esc(r.t.nam)}</td><td>${fmt(r.c.gross)}</td><td>${fmt(r.c.ktru)}</td><td><b>${fmt(r.c.net)}</b></td><td><button data-e="${r.i}">Sửa</button> <button class="danger" data-d="${r.i}">Xóa</button></td></tr>`).join('');
 $('#empty').hidden=T.length>0;
 const S=k=>rows.reduce((a,r)=>a+r.c[k],0);
 $('#sum').innerHTML=`<div>Số giáo viên<b>${rows.length}</b></div><div>Tổng thu nhập<b>${fmt(S('gross'))}</b></div><div>Tổng khấu trừ<b>${fmt(S('ktru'))}</b></div><div>Tổng thực lĩnh<b>${fmt(S('net'))}</b></div>`;
}
document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('#tabs button').forEach(x=>x.classList.toggle('on',x===b));
 ['ds','tp','nhap'].forEach(id=>$('#'+id).hidden=id!==b.dataset.t);
});
$('#q').oninput=render;
$('#tb').onclick=e=>{
 const b=e.target.closest('button');if(!b)return;
 if(b.dataset.e!==undefined)openEdit(+b.dataset.e);
 if(b.dataset.d!==undefined&&confirm('Xóa giáo viên này?')){T.splice(+b.dataset.d,1);save();render()}
};
$('#add').onclick=()=>openEdit(-1);
$('#clr').onclick=()=>{if(T.length&&confirm('Xóa toàn bộ danh sách?')){T=[];save();render()}};

/* ---------- Form thêm/sửa ---------- */
let cur=null,curI=-1;
function openEdit(i){
 curI=i;cur=i>=0?{...T[i]}:Object.fromEntries(FLD.map(f=>[f.k,f.d]));
 $('#dt').textContent=i>=0?'Sửa giáo viên':'Thêm giáo viên';
 $('#fields').innerHTML=FLD.map(f=>`<label>${f.l}<input data-k="${f.k}" ${f.t==='num'?'type="number" step="any" inputmode="decimal"':'type="text"'} value="${esc(cur[f.k])}"></label>`).join('');
 detail();$('#dlg').showModal();
}
function detail(){
 const c=calc(cur),r=(a,b,cls='')=>`<tr class="${cls}"><td>${a}</td><td>${fmt(b)}</td></tr>`;
 $('#detail').innerHTML=`<table>${r('Lương theo hệ số',c.base)}${r('Phụ cấp chức vụ',c.cv)}${r('Phụ cấp vượt khung',c.vk)}${r('Phụ cấp thâm niên ('+c.tnPct+'%)',c.tn)}${r('Phụ cấp ưu đãi ('+P.uudai+'%)',c.ud)}${r('Tiền 1 tiết dạy (ước tính)',c.tien1)}${r('Tiền dạy vượt giờ',c.vuot)}${r('Thu nhập khác',c.khac)}${r('Tổng thu nhập',c.gross,'t')}${r('BHXH',c.bhxh)}${r('BHYT',c.bhyt)}${r('BHTN',c.bhtn)}${r('Thuế TNCN',c.thue)}${r('Thực lĩnh',c.net,'t')}</table>`;
}
$('#fields').oninput=e=>{const k=e.target.dataset.k;if(!k)return;cur[k]=e.target.value;detail()};
$('#dlg').onclose=()=>{
 if($('#dlg').returnValue!=='ok')return;
 const o={};FLD.forEach(f=>o[f.k]=f.t==='num'?(cur[f.k]===''||cur[f.k]==null?'':+cur[f.k]):String(cur[f.k]||'').trim());
 curI>=0?T[curI]=o:T.push(o);save();render();
};
$('#save').onclick=()=>{$('#dlg').returnValue='ok'};

/* ---------- Thông số ---------- */
function renderParams(){
 $('#params').innerHTML=Object.keys(PDEF).map(k=>`<label>${PLAB[k][0]}<input type="number" step="any" data-p="${k}" value="${P[k]}"></label>`).join('');
}
$('#params').oninput=e=>{const k=e.target.dataset.p;if(k&&e.target.value!==''){P[k]=+e.target.value;save();render()}};
$('#rst').onclick=()=>{P={...PDEF};save();renderParams();render()};

/* ---------- Xuất Excel / mẫu ---------- */
$('#exp').onclick=()=>{
 if(!T.length)return alert('Danh sách trống');
 const H=['STT','Họ tên','Hệ số','Năm GD','Lương hệ số','PC chức vụ','PC vượt khung','PC thâm niên','PC ưu đãi','Dạy vượt giờ','Thu nhập khác','Tổng thu nhập','BHXH','BHYT','BHTN','Thuế TNCN','Thực lĩnh'];
 const rows=T.map((t,i)=>{const c=calc(t);return[i+1,t.name,t.heso,t.nam,c.base,c.cv,c.vk,c.tn,c.ud,c.vuot,c.khac,c.gross,c.bhxh,c.bhyt,c.bhtn,c.thue,c.net].map(v=>typeof v==='number'&&i>=0&&v>1000?Math.round(v):v)});
 const ws=XLSX.utils.aoa_to_sheet([H,...rows]);ws['!cols']=H.map((h,i)=>({wch:i==1?24:14}));
 const wb=XLSX.utils.book_new();XLSX.utils.book_append_sheet(wb,ws,'Bang luong');XLSX.writeFile(wb,'bang-luong-giao-vien.xlsx');
};
$('#tpl').onclick=()=>{
 const ws=XLSX.utils.aoa_to_sheet([FLD.map(f=>f.l.replace(/ \(.*\)/,'')),['Nguyễn Văn A',3.33,0,0,12,0,0,2,0,1],['Trần Thị B',2.67,0,0.2,6,0,3,0,1,1]]);
 const wb=XLSX.utils.book_new();XLSX.utils.book_append_sheet(wb,ws,'DanhSach');XLSX.writeFile(wb,'mau-danh-sach-giao-vien.xlsx');
};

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
  showMap();msg('');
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
  return o;
 }).filter(o=>o.name&&!/^(stt|cộng|tổng)/i.test(o.name)&&!/^\d+$/.test(o.name));
}
function preview(){
 const rows=build().slice(0,8);
 $('#prev').innerHTML=`<tr>${FLD.map(f=>`<th>${f.l.replace(/ \(.*\)/,'')}</th>`).join('')}</tr>`+rows.map(o=>`<tr>${FLD.map(f=>`<td>${esc(o[f.k])}</td>`).join('')}</tr>`).join('');
 msg(`Sẽ nhập ${build().length} giáo viên (xem trước 8 dòng đầu).`);
}
$('#doimp').onclick=()=>{
 const rows=build();if(!rows.length)return alert('Không có dòng hợp lệ. Hãy kiểm tra cột “Họ và tên”.');
 T=$('#repl').checked?rows:T.concat(rows);save();render();
 $('#map').hidden=true;msg('Đã nhập '+rows.length+' giáo viên.');
 document.querySelector('#tabs button[data-t=ds]').click();
};

renderParams();render();
if('serviceWorker' in navigator&&location.protocol.startsWith('http'))navigator.serviceWorker.register('sw.js');
