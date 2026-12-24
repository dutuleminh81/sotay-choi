/* Đồ thị động đi kèm mô hình trong Sách 3D.
   Mỗi mô hình có một hàm trả về mô tả đồ thị theo tham số hiện tại:
   - fn:   các đường y=f(x) theo một thanh trượt, có điểm đánh dấu giá trị hiện tại
   - time: các đại lượng ghi lại theo thời gian khi học sinh kéo hình
   - bars: biểu đồ cột (tần suất, tỉ lệ phần trăm)
   - pts:  dãy giá trị theo số lần thử */
(function(){
'use strict';
var BL='#3a7bf0',OR='#f08a24',GR='#22a35a',RD='#d9443a',PU='#9b4fd1',GY='#7b8494';
function V(x,z){return {x:x,z:z};}
function ang(p,a,b){var ux=a.x-p.x,uz=a.z-p.z,wx=b.x-p.x,wz=b.z-p.z;var d=Math.sqrt((ux*ux+uz*uz)*(wx*wx+wz*wz));return d?Math.acos(Math.max(-1,Math.min(1,(ux*wx+uz*wz)/d)))*180/Math.PI:0;}
function dst(a,b){return Math.hypot(a.x-b.x,a.z-b.z);}
function mid(a,b){return V((a.x+b.x)/2,(a.z+b.z)/2);}
var DEG=Math.PI/180;
var HT=[148,150,151,152,152,153,154,154,155,155,156,156,157,157,157,158,158,158,159,159,160,160,160,161,161,162,162,163,163,164,165,165,166,167,168,169,170,171,173,175];
var CL=[BL,OR,GR,PU,'#2aa7c4',RD];
function line2(a,b,k){return b?function(x){return (k-a*x)/b;}:function(){return NaN;};}
var G={
 lineeq:function(c,p){return{t:'fn',title:p.b?'Mọi nghiệm (x; y) nằm trên một đường thẳng':'b = 0: nghiệm là đường thẳng đứng',xl:'x',yl:'y',x0:-5,x1:5,yr:[-6,6],axes:1,vl:!p.b&&p.a?p.k/p.a:null,pts:[[p.x,p.y]],fs:[{n:'đường thẳng ax + by = c',c:BL,f:line2(p.a,p.b,p.k)}]};},
 system:function(c,p){var D=p.a1*p.b2-p.a2*p.b1,s=D?[[(p.c1*p.b2-p.c2*p.b1)/D,(p.a1*p.c2-p.a2*p.c1)/D]]:[];return{t:'fn',title:'Nghiệm của hệ là giao điểm hai đường thẳng',xl:'x',yl:'y',x0:-6,x1:6,yr:[-8,8],axes:1,vl:!p.b1&&p.a1?p.c1/p.a1:!p.b2&&p.a2?p.c2/p.a2:null,pts:s,fs:[{n:'phương trình (1)',c:BL,f:line2(p.a1,p.b1,p.c1)},{n:'phương trình (2)',c:OR,f:line2(p.a2,p.b2,p.c2)}]};},
 meet:function(c,p){return{t:'fn',title:'Vị trí hai xe tính từ A: cắt nhau tại lúc gặp',xl:'t (giờ)',yl:'km',x0:0,x1:4,yr:[0,p.s],mx:p.t,fs:[{n:'xe A',c:BL,f:function(t){return Math.min(p.x*t,p.s);}},{n:'xe B',c:OR,f:function(t){return Math.max(p.s-p.y*t,0);}}]};},
 prodzero:function(c,p){return{t:'fn',title:'y = (x − a)(x − b) bằng 0 tại x = a và x = b',xl:'x',yl:'y',x0:-4,x1:4,axes:1,mx:p.x,pts:[[p.a,0],[p.b,0]],fs:[{n:'y',c:BL,f:function(x){return (x-p.a)*(x-p.b);}}]};},
 ineq:function(c,p){return{t:'fn',title:'Hai vế k(a + c) và k(b + c) khi k thay đổi: đổi chiều tại k = 0',xl:'k',yl:'giá trị',x0:-2,x1:2,axes:1,mx:p.k,vl:0,fs:[{n:'k(a+c)',c:BL,f:function(k){return k*(p.a+p.m);}},{n:'k(b+c)',c:OR,f:function(k){return k*(p.b+p.m);}}]};},
 ineqsol:function(c,p){return{t:'fn',title:'Dấu của ax + b: xét phần đồ thị nằm trên hay dưới trục hoành',xl:'x',yl:'y',x0:-6,x1:6,axes:1,mx:p.x,pts:p.a?[[-p.b/p.a,0]]:[],fs:[{n:'y = ax + b',c:BL,f:function(x){return p.a*x+p.b;}}]};},
 sqrt:function(c,p){return{t:'fn',title:'y = √a tăng chậm dần khi a tăng',xl:'a',yl:'√a',x0:0,x1:25,mx:p.A,fs:[{n:'√a',c:BL,f:function(x){return Math.sqrt(x);}}]};},
 sqrtmul:function(c,p){return{t:'fn',title:'√a + √b luôn lớn hơn √(a + b) (b = '+fx(p.b)+')',xl:'a',yl:'giá trị',x0:0,x1:9,mx:p.a,fs:[{n:'√a·√b = √(ab)',c:GR,f:function(a){return Math.sqrt(a*p.b);}},{n:'√a + √b',c:BL,f:function(a){return Math.sqrt(a)+Math.sqrt(p.b);}},{n:'√(a+b)',c:OR,f:function(a){return Math.sqrt(a+p.b);}}]};},
 spiral:function(c,p){return{t:'fn',title:'Độ dài cạnh huyền √(n + 1)',xl:'n',yl:'độ dài',x0:0,x1:16,mx:p.n,fs:[{n:'√(n+1)',c:BL,f:function(x){return Math.sqrt(x+1);}}]};},
 cbrt:function(c,p){return{t:'fn',title:'Căn bậc ba và căn bậc hai của a',xl:'a',yl:'giá trị',x0:0,x1:64,mx:p.V,fs:[{n:'∛a',c:BL,f:function(x){return Math.cbrt(x);}},{n:'√a',c:OR,f:function(x){return Math.sqrt(x);}}]};},
 trig:function(c,p){return{t:'fn',title:'sin, cos, tan theo góc α',xl:'α (độ)',yl:'tỉ số',x0:0,x1:90,yr:[0,2],mx:p.g,fs:[{n:'sin',c:BL,f:function(x){return Math.sin(x*DEG);}},{n:'cos',c:OR,f:function(x){return Math.cos(x*DEG);}},{n:'tan',c:GR,f:function(x){return x>89.5?NaN:Math.tan(x*DEG);}}]};},
 tower:function(c,p){return{t:'fn',title:'Chiều cao tháp theo góc nâng (d = '+p.d+' m)',xl:'góc nâng (độ)',yl:'m',x0:10,x1:65,mx:p.g,fs:[{n:'h = d·tan α + chiều cao giác kế',c:BL,f:function(g){return p.d*Math.tan(g*DEG)+p.h0;}}]};},
 circle9:function(c,p){var q=c.pts;return{t:'time',title:'OM và ON so với bán kính R khi kéo điểm',vals:[{n:'OM',c:BL,v:Math.hypot(q[0].x,q[0].z)},{n:'ON',c:OR,v:Math.hypot(q[1].x,q[1].z)},{n:'R',c:RD,v:p.r,dash:1}]};},
 chord:function(c,p){return{t:'fn',title:'Dây AB và khoảng cách OH theo góc ở tâm',xl:'góc ở tâm (độ)',yl:'độ dài',x0:0,x1:180,mx:p.g,fs:[{n:'AB',c:BL,f:function(g){return 2*p.r*Math.sin(g*DEG/2);}},{n:'OH',c:OR,f:function(g){return p.r*Math.cos(g*DEG/2);}}]};},
 sector:function(c,p){if(p.ring){return{t:'fn',title:'Diện tích hình vành khuyên theo bán kính trong r',xl:'r',yl:'S',x0:0,x1:p.R,mx:Math.min(p.r,p.R-.1),fs:[{n:'π(R² − r²)',c:GR,f:function(r){return Math.PI*(p.R*p.R-r*r);}}]};}
   return{t:'fn',title:'Độ dài cung và diện tích quạt tỉ lệ thuận với n',xl:'n (độ)',yl:'giá trị',x0:0,x1:360,mx:p.n,fs:[{n:'độ dài cung',c:BL,f:function(n){return n/180*Math.PI*p.R;}},{n:'diện tích quạt',c:OR,f:function(n){return n/360*Math.PI*p.R*p.R;}}]};},
 linecircle:function(c,p){return{t:'fn',title:'Độ dài dây AB = 2√(R² − d²) theo khoảng cách d',xl:'d',yl:'AB',x0:0,x1:4,mx:p.d,vl:p.r,note:'Vạch đỏ: d = R (tiếp xúc). Bên phải vạch: không có điểm chung.',fs:[{n:'AB',c:BL,f:function(d){return d<p.r?2*Math.sqrt(p.r*p.r-d*d):0;}}]};},
 twocircles:function(c,p){var R=p.R,r=p.r;return{t:'fn',title:'Độ dài dây chung theo OO′ (bằng 0 khi tiếp xúc)',xl:'OO′',yl:'dây chung',x0:0,x1:6.5,mx:p.d,vl:R+r,note:'Vạch đỏ: OO′ = R + r',fs:[{n:'dây chung',c:BL,f:function(d){if(d<1e-6)return 0;var x=(d*d+R*R-r*r)/(2*d),h=R*R-x*x;return h>0?2*Math.sqrt(h):0;}}]};},
 parabola:function(c,p){return{t:'fn',title:'y = '+fx(p.a)+'x² so với y = x²',xl:'x',yl:'y',x0:-4,x1:4,yr:[-10,10],axes:1,mx:p.x,fs:[{n:'y = ax²',c:BL,f:function(x){return p.a*x*x;}},{n:'y = x²',c:GY,dash:1,f:function(x){return x*x;}}]};},
 quadratic:function(c,p){return{t:'fn',title:'Biệt thức Δ = b² − 4ac theo c: đổi dấu thì số nghiệm đổi',xl:'c',yl:'Δ',x0:-4,x1:4,axes:1,mx:p.cc,fs:[{n:'Δ',c:PU,f:function(k){return p.b*p.b-4*p.a*k;}}]};},
 viete:function(c,p){return{t:'fn',title:'Tích u(S − u) theo u: đạt P tại hai nghiệm',xl:'u',yl:'tích',x0:0,x1:p.S,mx:Math.min(p.u,p.S),fs:[{n:'u(S − u)',c:BL,f:function(u){return u*(p.S-u);}},{n:'P = '+p.P,c:RD,dash:1,f:function(){return p.P;}}]};},
 garden:function(c,p){return{t:'fn',title:'Diện tích x(x + '+p.d+') theo chiều rộng x',xl:'x (m)',yl:'m²',x0:0,x1:16,mx:p.x,fs:[{n:'diện tích',c:GR,f:function(x){return x*(x+p.d);}},{n:'cần đạt',c:RD,dash:1,f:function(){return p.S;}}]};},
 freqbars:function(c,p){var v=[0,1,2,3,4,5].map(function(i){return p['v'+i];}),N=v.reduce(function(a,b){return a+b;},0)||1;return{t:'bars',title:'Tần số tương đối của từng điểm',labels:['5','6','7','8','9','10'],vals:v.map(function(x){return x/N*100;}),cols:CL,unit:'%'};},
 relfreq:function(c,p){var v=[p.v0,p.v1,p.v2,p.v3];return{t:'bars',title:'Tần số (số học sinh) của từng cách đến trường',labels:['Đi bộ','Xe đạp','Xe buýt','Xe máy'],vals:v,cols:CL};},
 histo:function(c,p){var a=145,n=Math.ceil(31/p.w),L=[],V=[],C=[];for(var i=0;i<n;i++){var lo=a+i*p.w;L.push(n>8&&i%2?'':String(lo));V.push(HT.filter(function(x){return x>=lo&&x<lo+p.w;}).length);C.push(BL);}return{t:'bars',title:'Tần số của từng nhóm (nhãn: đầu mút trái, cm)',labels:L,vals:V,cols:C};},
 twodice:function(c){var L=[],V=[],C=[];for(var s=2;s<=12;s++){L.push(String(s));V.push((6-Math.abs(s-7))/36*100);C.push(s===7?OR:BL);}return{t:'bars',title:'Xác suất của tổng số chấm khi gieo hai xúc xắc (%)',labels:L,vals:V,cols:C};},
 urn:function(c,p){var N=p.d+p.x+p.t||1,f=c.n?c.k/c.n*100:0;return{t:'bars',title:'Bi đỏ: xác suất và tần suất sau '+c.n+' lần lấy',labels:['Xác suất','Tần suất'],vals:[p.d/N*100,f],cols:[RD,OR],unit:'%'};},
 inscribed:function(c,p){return{t:'fn',title:'Góc ở tâm và góc nội tiếp theo số đo cung bị chắn',xl:'sđ cung (độ)',yl:'độ',x0:0,x1:360,mx:p.g,fs:[{n:'sđ cung (góc ở tâm)',c:OR,f:function(g){return g;}},{n:'góc nội tiếp',c:BL,f:function(g){return g/2;}}]};},
 circumin:function(c){var A=c.pts[0],B=c.pts[1],C_=c.pts[2],a=dst(B,C_),b=dst(A,C_),e=dst(A,B),s=(a+b+e)/2,S=Math.sqrt(Math.max(1e-9,s*(s-a)*(s-b)*(s-e)));return{t:'time',title:'R (ngoại tiếp) và r (nội tiếp) khi kéo đỉnh',vals:[{n:'R',c:OR,v:Math.min(12,a*b*e/(4*S))},{n:'r',c:GR,v:S/s},{n:'2r',c:GY,v:2*S/s,dash:1}],note:'R luôn lớn hơn hoặc bằng 2r; bằng nhau khi tam giác đều.'};},
 cyclic:function(c,p){function pl(t,k){return V(3.2*k*Math.cos(t*DEG),-3.2*k*Math.sin(t*DEG));}var A=pl(p.a,1),B=pl(p.b,1),C_=pl(p.cc,1);function tg(k){var D=pl(p.d,k);return ang(B,A,C_)+ang(D,A,C_);}return{t:'fn',title:'Tổng B + D khi kéo D rời đường tròn (k = 1: trên đường tròn)',xl:'OD : R',yl:'độ',x0:.5,x1:1.4,mx:p.k,vl:1,fs:[{n:'B + D',c:BL,f:tg},{n:'180°',c:RD,dash:1,f:function(){return 180;}}]};},
 regular:function(c,p){return{t:'fn',title:'Số đo mỗi góc của đa giác đều n cạnh',xl:'n',yl:'độ',x0:3,x1:12,mx:p.n,fs:[{n:'(n − 2)·180° : n',c:BL,f:function(n){return (n-2)*180/n;}},{n:'góc quay 360° : n',c:OR,f:function(n){return 360/n;}}]};},
 cylcone:function(c,p){return{t:'fn',title:'Thể tích hình trụ gấp 3 lần hình nón (h = '+fx(p.h)+')',xl:'r',yl:'V',x0:0,x1:2.5,mx:p.r,fs:[{n:'V trụ = πr²h',c:BL,f:function(r){return Math.PI*r*r*p.h;}},{n:'V nón = πr²h : 3',c:OR,f:function(r){return Math.PI*r*r*p.h/3;}}]};},
 sphere:function(c,p){return{t:'fn',title:'Diện tích mặt cầu và thể tích hình cầu theo R',xl:'R',yl:'',x0:0,x1:4,mx:p.r,note:'Hai đường cắt nhau tại R = 3.',fs:[{n:'S = 4πR²',c:BL,f:function(r){return 4*Math.PI*r*r;}},{n:'V = 4πR³ : 3',c:OR,f:function(r){return 4/3*Math.PI*r*r*r;}}]};},
 mix:function(c,p){return{t:'fn',title:'Nồng độ hỗn hợp khi thêm dần loại II (loại I: '+p.x+' g)',xl:'loại II (g)',yl:'%',x0:1,x1:300,mx:Math.max(1,p.y),fs:[{n:'hỗn hợp',c:BL,f:function(y){return (p.a*p.x+p.b*y)/(p.x+y);}},{n:'loại I',c:GY,dash:1,f:function(){return p.a;}},{n:'loại II',c:OR,dash:1,f:function(){return p.b;}}]};},
 gene:function(c,p){var q=[1,.5,0],P1=q[p.p1],P2=q[p.p2],aa=(1-P1)*(1-P2),N=c.cnt[0]+c.cnt[1];return{t:'bars',title:'Hạt vàng và hạt xanh: xác suất, tần suất ('+N+' cây)',labels:['XS vàng','TS vàng','XS xanh','TS xanh'],vals:[(1-aa)*100,N?c.cnt[0]/N*100:0,aa*100,N?c.cnt[1]/N*100:0],cols:['#d9a514','#eccb6a',GR,'#8fd1a8'],unit:'%'};}
};
function fx(v){return (Math.round(v*100)/100).toString().replace('.',',');}
function sg(v){return (v<0?'− ':'+ ')+fx(Math.abs(v));}

/* ---------- vẽ ---------- */
function Graph(el){
  this.el=el;el.innerHTML='<div class="gh"><b></b><span class="gl"></span></div><canvas></canvas><div class="gn"></div>';
  this.cv=el.querySelector('canvas');this.hist=[];this.t0=performance.now();this.spec=null;
}
Graph.prototype.reset=function(){this.hist=[];this.t0=performance.now();};
Graph.prototype.update=function(key,ctx){
  var f=G[key];if(!f){this.el.style.display='none';this.spec=null;return;}
  var s;try{s=f(ctx,ctx.params);}catch(e){s=null;}
  this.spec=s;if(!s)return;
  if(s.t==='time'){var t=(performance.now()-this.t0)/1000;this.hist.push({t:t,v:s.vals.map(function(x){return x.v;})});if(this.hist.length>600)this.hist.shift();}
  this.draw();
};
Graph.prototype.draw=function(){
  var s=this.spec;if(!s)return;var el=this.el,cv=this.cv;
  el.querySelector('.gh b').textContent=s.title;
  var leg=(s.fs||(s.t==='time'?s.vals:[])).map(function(x){return '<i style="background:'+x.c+'"></i>'+x.n;}).join(' ');
  el.querySelector('.gl').innerHTML=leg;el.querySelector('.gn').textContent=s.note||'';
  var W=cv.clientWidth||380,H=cv.clientHeight||190,dpr=Math.min(2,window.devicePixelRatio||1);
  if(cv.width!==Math.round(W*dpr)||cv.height!==Math.round(H*dpr)){cv.width=Math.round(W*dpr);cv.height=Math.round(H*dpr);}
  var g=cv.getContext('2d');g.setTransform(dpr,0,0,dpr,0,0);g.clearRect(0,0,W,H);
  var L=42,R=12,Tp=10,B=26,pw=W-L-R,ph=H-Tp-B;
  g.font='11px system-ui,"Segoe UI",sans-serif';
  var x0,x1,y0,y1,i,k;
  if(s.t==='fn'){
    x0=s.x0;x1=s.x1;var lines=s.fs.map(function(fn){var a=[];for(i=0;i<=240;i++){var x=x0+(x1-x0)*i/240,y=fn.f(x);a.push([x,isFinite(y)?y:NaN]);}return a;});
    y0=Infinity;y1=-Infinity;lines.forEach(function(a){a.forEach(function(q){if(!isNaN(q[1])){var y=q[1];if(s.yr){y=Math.max(s.yr[0],Math.min(s.yr[1],y));}y0=Math.min(y0,y);y1=Math.max(y1,y);}});});
    if(s.axes||y0>0&&y0<(y1-y0)*.6)y0=Math.min(0,y0);if(y1<0)y1=0;
  }else if(s.t==='time'){
    var h=this.hist,tn=h.length?h[h.length-1].t:0;x0=Math.max(0,tn-30);x1=Math.max(x0+10,tn);
    y0=Infinity;y1=-Infinity;h.forEach(function(q){q.v.forEach(function(v){y0=Math.min(y0,v);y1=Math.max(y1,v);});});
    if(!isFinite(y0)){y0=0;y1=1;}var pad=Math.max(.5,(y1-y0)*.25);y0=Math.max(0,y0-pad);y1+=pad;
  }else if(s.t==='bars'){x0=0;x1=s.vals.length;y0=0;y1=Math.max(s.ymax||0,Math.max.apply(null,s.vals)*1.15,s.ref?s.ref*1.4:0)||1;}
  else{var n=s.ys.length;x0=1;x1=Math.max(10,n);y0=0;y1=1;}
  if(y1-y0<1e-6){y1=y0+1;}
  if(s.t==='fn'){var py=(y1-y0)*.08;y1+=py;if(y0<0||s.axes)y0-=py;}
  function X(x){return L+(x-x0)/(x1-x0)*pw;}function Y(y){return Tp+(1-(y-y0)/(y1-y0))*ph;}
  // lưới + trục
  g.strokeStyle='#e6dccb';g.lineWidth=1;g.fillStyle='#7a6e60';g.textAlign='right';g.textBaseline='middle';
  var ys=nice(y0,y1,4);ys.forEach(function(v){g.beginPath();g.moveTo(L,Y(v));g.lineTo(L+pw,Y(v));g.stroke();g.fillText(lab(v),L-5,Y(v));});
  g.textAlign='center';g.textBaseline='top';
  if(s.t!=='bars'){var xs=nice(x0,x1,5);xs.forEach(function(v){g.beginPath();g.moveTo(X(v),Tp);g.lineTo(X(v),Tp+ph);g.stroke();g.fillText(lab(v),X(v),Tp+ph+4);});}
  g.strokeStyle='#8c7f6e';g.lineWidth=1.2;g.beginPath();g.moveTo(L,Tp);g.lineTo(L,Tp+ph);g.lineTo(L+pw,Tp+ph);g.stroke();
  if(y0<0&&y1>0){g.strokeStyle='#8c7f6e';g.beginPath();g.moveTo(L,Y(0));g.lineTo(L+pw,Y(0));g.stroke();}
  if(s.axes&&x0<0&&x1>0){g.beginPath();g.moveTo(X(0),Tp);g.lineTo(X(0),Tp+ph);g.stroke();}
  g.textAlign='right';g.fillStyle='#5b5046';g.fillText(s.t==='time'?'t (giây)':(s.xl||''),L+pw,Tp+ph+14>H-12?H-12:Tp+ph+14);
  g.save();g.beginPath();g.rect(L,Tp,pw,ph);g.clip();
  if(s.vl!=null&&s.vl>=x0&&s.vl<=x1){g.strokeStyle='rgba(217,68,58,.5)';g.setLineDash([4,4]);g.beginPath();g.moveTo(X(s.vl),Tp);g.lineTo(X(s.vl),Tp+ph);g.stroke();g.setLineDash([]);}
  if(s.t==='fn'){
    lines.forEach(function(a,j){var fn=s.fs[j];g.strokeStyle=fn.c;g.lineWidth=fn.dash?2:2.6;g.setLineDash(fn.dash?[6,4]:[]);g.beginPath();var pen=false,prev=null;
      a.forEach(function(q){if(isNaN(q[1])||(prev&&Math.abs(q[1]-prev)>(y1-y0)*.8)){pen=false;prev=isNaN(q[1])?null:q[1];return;}var yy=Y(q[1]);if(!pen){g.moveTo(X(q[0]),yy);pen=true;}else g.lineTo(X(q[0]),yy);prev=q[1];});g.stroke();g.setLineDash([]);});
    if(s.hole){g.fillStyle='#fff';g.strokeStyle=BL;g.lineWidth=2;g.beginPath();g.arc(X(s.hole[0]),Y(s.hole[1]),4.5,0,7);g.fill();g.stroke();}
    if(s.mx!=null){g.strokeStyle='rgba(60,50,40,.45)';g.setLineDash([3,3]);g.beginPath();g.moveTo(X(s.mx),Tp);g.lineTo(X(s.mx),Tp+ph);g.stroke();g.setLineDash([]);
      s.fs.forEach(function(fn){var y=fn.f(s.mx);if(isFinite(y)&&y>=y0&&y<=y1){g.fillStyle=fn.c;g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.arc(X(s.mx),Y(y),5,0,7);g.fill();g.stroke();}});}
    (s.pts||[]).forEach(function(q){g.fillStyle=RD;g.strokeStyle='#fff';g.lineWidth=2;g.beginPath();g.arc(X(q[0]),Y(q[1]),5,0,7);g.fill();g.stroke();});
  }else if(s.t==='time'){
    var hh=this.hist;s.vals.forEach(function(vv,j){g.strokeStyle=vv.c;g.lineWidth=vv.w||2;g.setLineDash(vv.dash?[6,5]:[]);g.beginPath();var st=false;hh.forEach(function(q){if(q.t<x0-1)return;var xx=X(q.t),yy=Y(q.v[j]);if(!st){g.moveTo(xx,yy);st=true;}else g.lineTo(xx,yy);});g.stroke();g.setLineDash([]);});
  }else if(s.t==='bars'){
    var bw=pw/s.vals.length;s.vals.forEach(function(v,j){g.fillStyle=s.cols[j];g.fillRect(X(j)+bw*.2,Y(v),bw*.6,Y(0)-Y(v));g.fillStyle='#3a2e25';g.textAlign='center';g.textBaseline='bottom';g.fillText(lab(v)+(s.unit||''),X(j)+bw/2,Y(v)-2);});
    if(s.ref!=null){g.strokeStyle=RD;g.lineWidth=2;g.setLineDash([6,4]);g.beginPath();g.moveTo(L,Y(s.ref));g.lineTo(L+pw,Y(s.ref));g.stroke();g.setLineDash([]);}
  }else{
    g.strokeStyle=RD;g.lineWidth=1.6;g.setLineDash([6,4]);g.beginPath();g.moveTo(L,Y(s.ref));g.lineTo(L+pw,Y(s.ref));g.stroke();g.setLineDash([]);
    var ysx=s.ys,nn=ysx.length;if(nn){g.strokeStyle=s.c;g.lineWidth=2.2;g.beginPath();var step=Math.max(1,Math.floor(nn/400));for(k=0;k<nn;k+=step){var xx=X(k+1),yy=Y(ysx[k]);k?g.lineTo(xx,yy):g.moveTo(xx,yy);}g.lineTo(X(nn),Y(ysx[nn-1]));g.stroke();}
  }
  g.restore();
  if(s.t==='bars'){g.fillStyle='#5b5046';g.textAlign='center';g.textBaseline='top';var bw2=pw/s.labels.length;s.labels.forEach(function(t,j){g.fillText(t,X(j)+bw2/2,Tp+ph+4);});}
};
function nice(a,b,n){var span=b-a;if(!(span>0))return[a];var st=Math.pow(10,Math.floor(Math.log10(span/n))),e=span/n/st;st*=e>=5?5:e>=2?2:1;var out=[];for(var v=Math.ceil(a/st)*st;v<=b+1e-9;v+=st)out.push(Math.abs(v)<1e-9?0:v);return out;}
function lab(v){var a=Math.abs(v),s=a>=100?Math.round(v).toString():a>=10?(Math.round(v*10)/10).toString():(Math.round(v*100)/100).toString();return s.replace('.',',').replace('-','−');}
window.T8GRAPH={has:function(k){return !!G[k];},create:function(el){return new Graph(el);},specs:G};
})();
