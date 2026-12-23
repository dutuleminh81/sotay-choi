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
var G={
 monomial:function(c,p){var d=[function(x){return x*x*p.y;},function(x){return x*p.y*p.y;},function(x){return x*x*x;}][p.t||0],nm=['x^2y','xy^2','x^3'][p.t||0];
   return{t:'fn',title:'Giá trị của '+p.k+nm+' khi x thay đổi',xl:'x',yl:'giá trị',x0:0,x1:2.6,mx:p.x,fs:[{n:p.k+nm,c:BL,f:function(x){return p.k*d(x);}}]};},
 polyblocks:function(c,p){return{t:'fn',title:'Giá trị đa thức P(x) = '+p.a+'x² '+sg(p.b)+'x '+sg(p.cc),xl:'x',yl:'P(x)',x0:-3,x1:3,mx:p.x,fs:[{n:'P(x)',c:BL,f:function(x){return p.a*x*x+p.b*x+p.cc;}}]};},
 areamult:function(c,p){return{t:'fn',title:'Diện tích (x + a)(x + b) theo x',xl:'x',yl:'S',x0:0,x1:4,mx:p.x,fs:[{n:'(x+a)(x+b)',c:BL,f:function(x){return (x+p.a)*(x+p.b);}},{n:'x²',c:GY,f:function(x){return x*x;}}]};},
 square_sum:function(c,p){if(p.m)return{t:'fn',title:'a² − b² và (a − b)(a + b) theo a (trùng nhau)',xl:'a',yl:'giá trị',x0:0,x1:4,mx:p.a,fs:[{n:'a² − b²',c:BL,f:function(a){return a*a-p.b*p.b;}},{n:'(a−b)(a+b)',c:OR,dash:1,f:function(a){return (a-p.b)*(a+p.b);}}]};
   return{t:'fn',title:'(a + b)² luôn lớn hơn a² + b² đúng 2ab',xl:'a',yl:'giá trị',x0:0,x1:4,mx:p.a,fs:[{n:'(a+b)²',c:BL,f:function(a){return (a+p.b)*(a+p.b);}},{n:'a²+b²',c:OR,f:function(a){return a*a+p.b*p.b;}}]};},
 cube_sum:function(c,p){return{t:'fn',title:'(a + b)³ so với a³ + b³ khi a thay đổi',xl:'a',yl:'giá trị',x0:0,x1:3,mx:p.a,fs:[{n:'(a+b)³',c:BL,f:function(a){return Math.pow(a+p.b,3);}},{n:'a³+b³',c:OR,f:function(a){return a*a*a+p.b*p.b*p.b;}}]};},
 cube_diff:function(c,p){return{t:'fn',title:'a³ − b³ so với (a − b)³ khi a thay đổi',xl:'a',yl:'giá trị',x0:0,x1:3.6,mx:p.a,fs:[{n:'a³−b³',c:BL,f:function(a){return a*a*a-p.b*p.b*p.b;}},{n:'(a−b)³',c:OR,f:function(a){return Math.pow(a-p.b,3);}}]};},
 factor:function(c,p){var s=p.p+p.q,pr=p.p*p.q;return{t:'fn',title:'y = x² + '+s+'x + '+pr+' = (x + '+p.p+')(x + '+p.q+')',xl:'x',yl:'y',x0:-6,x1:1.5,pts:[[-p.p,0],[-p.q,0]],note:'Đồ thị cắt trục hoành tại x = −'+p.p+' và x = −'+p.q,fs:[{n:'y',c:BL,f:function(x){return x*x+s*x+pr;}}]};},
 quad:function(c){var q=c.pts,n='ABCD',vals=[],s=0;for(var i=0;i<4;i++){var a=ang(q[i],q[(i+3)%4],q[(i+1)%4]);s+=a;vals.push({n:'∠'+n[i],c:[BL,OR,GR,PU][i],v:a});}vals.push({n:'Tổng',c:RD,v:s,w:3});
   return{t:'time',title:'Số đo các góc khi kéo đỉnh (độ)',vals:vals};},
 trapezoid:function(c,p){return{t:'fn',title:'Diện tích hình thang S = (đáy lớn + đáy nhỏ)·h : 2',xl:'h',yl:'S',x0:0,x1:4,mx:p.h,fs:[{n:'S',c:BL,f:function(h){return (p.b1+p.b2)*h/2;}}]};},
 parallelogram:function(c){var A=c.pts[0],B=c.pts[1],D=c.pts[2],C_=V(B.x+D.x-A.x,B.z+D.z-A.z),O=mid(A,C_);
   return{t:'time',title:'Giao điểm O của hai đường chéo khi kéo đỉnh',vals:[{n:'OA',c:BL,v:dst(O,A),w:3},{n:'OC',c:OR,v:dst(O,C_),dash:1},{n:'OB',c:GR,v:dst(O,B),w:3},{n:'OD',c:PU,v:dst(O,D),dash:1}]};},
 rectangle:function(c,p){var w=p.w,h=p.h;return{t:'fn',title:'Hai đường chéo theo góc A: bằng nhau khi Â = 90°',xl:'Â (độ)',yl:'độ dài',x0:40,x1:140,mx:p.g,vl:90,fs:[{n:'AC',c:BL,f:function(g){return Math.sqrt(w*w+h*h+2*w*h*Math.cos(g*DEG));}},{n:'BD',c:OR,f:function(g){return Math.sqrt(w*w+h*h-2*w*h*Math.cos(g*DEG));}}]};},
 rhombus:function(c,p){var a=p.a;return{t:'fn',title:'Hai đường chéo hình thoi theo góc A (bằng nhau ⇒ hình vuông)',xl:'Â (độ)',yl:'độ dài',x0:30,x1:150,mx:p.g,vl:90,fs:[{n:'AC',c:BL,f:function(g){return 2*a*Math.cos(g/2*DEG);}},{n:'BD',c:OR,f:function(g){return 2*a*Math.sin(g/2*DEG);}}]};},
 thales:function(c,p){return{t:'fn',title:'Tỉ số theo vị trí của DE',xl:'AD/AB',yl:'tỉ số',x0:.05,x1:.95,mx:p.t,yr:[0,5],fs:[{n:'AD/AB = AE/AC = DE/BC',c:BL,f:function(t){return t;}},{n:'AD/DB = AE/EC',c:OR,f:function(t){return t/(1-t);}}]};},
 midline:function(c){var A=c.pts[0],B=c.pts[1],C_=c.pts[2];return{t:'time',title:'MN và BC : 2 khi kéo đỉnh (luôn bằng nhau)',vals:[{n:'MN',c:BL,v:dst(mid(A,B),mid(A,C_)),w:4},{n:'BC : 2',c:OR,v:dst(B,C_)/2,dash:1}]};},
 bisector:function(c){var A=c.pts[0],B=c.pts[1],C_=c.pts[2],ab=dst(A,B),ac=dst(A,C_),t=ab/(ab+ac),D=V(B.x+(C_.x-B.x)*t,B.z+(C_.z-B.z)*t);
   return{t:'time',title:'DB : DC và AB : AC khi kéo đỉnh (luôn bằng nhau)',vals:[{n:'DB : DC',c:BL,v:dst(D,B)/dst(D,C_),w:4},{n:'AB : AC',c:OR,v:ab/ac,dash:1}]};},
 databars:function(c,p){var v=[p.v0,p.v1,p.v2,p.v3],S=v.reduce(function(a,b){return a+b;},0)||1;return{t:'bars',title:'Tỉ lệ phần trăm số học sinh thích từng môn',labels:['Toán','Văn','Anh','KHTN'],vals:v.map(function(x){return x/S*100;}),cols:[BL,OR,GR,PU],unit:'%'};},
 fraction:function(c,p){var F=[{n:'(x²−1)/(x−1)',f:function(x){return (x*x-1)/(x-1);},bad:1},{n:'2/x',f:function(x){return 2/x;},bad:0},{n:'x/(x+2)',f:function(x){return x/(x+2);},bad:-2}][p.k||0];
   return{t:'fn',title:'Đồ thị y = '+F.n+' (không xác định tại x = '+F.bad+')',xl:'x',yl:'y',x0:-5,x1:5,yr:[-6,6],mx:p.x,vl:F.bad,hole:F.bad===1?[1,2]:null,fs:[{n:F.n,c:BL,f:function(x){return Math.abs(x-F.bad)<1e-6?NaN:F.f(x);}}]};},
 balance:function(c,p){return{t:'fn',title:'Vế trái và vế phải theo x: cắt nhau tại nghiệm',xl:'x',yl:'giá trị',x0:0,x1:6,mx:p.x,fs:[{n:'vế trái '+p.a+'x+'+p.b,c:BL,f:function(x){return p.a*x+p.b;}},{n:'vế phải '+p.cc+'x+'+p.d,c:OR,f:function(x){return p.cc*x+p.d;}}]};},
 graph:function(c,p){return{t:'fn',title:'y = '+fx(p.a)+'x '+sg(p.b),xl:'x',yl:'y',x0:-4,x1:4,mx:p.x,axes:1,fs:[{n:'y',c:BL,f:function(x){return p.a*x+p.b;}}]};},
 slope:function(c,p){return{t:'fn',title:'Hai đường thẳng d₁, d₂',xl:'x',yl:'y',x0:-4,x1:4,axes:1,fs:[{n:'d₁',c:BL,f:function(x){return p.a1*x+p.b1;}},{n:'d₂',c:OR,f:function(x){return p.a2*x+p.b2;}}]};},
 dice:function(c){var N=c.cnt.reduce(function(a,b){return a+b;},0);return{t:'bars',title:'Tần suất từng mặt sau '+N+' lần gieo (vạch đỏ: 1/6)',labels:['1','2','3','4','5','6'],vals:c.cnt.map(function(k){return N?k/N:0;}),cols:[BL,BL,BL,BL,BL,BL],ref:1/6,ymax:.5};},
 coins:function(c){return{t:'pts',title:'Tần suất mặt Ngửa theo số lần tung (đường đỏ: 0,5)',xl:'số lần tung',ys:c.hist,ref:.5,c:OR};},
 similar:function(c,p){return{t:'fn',title:'Tỉ số cạnh và tỉ số diện tích theo k',xl:'k',yl:'tỉ số',x0:.3,x1:2,mx:p.k,fs:[{n:'tỉ số cạnh = k',c:BL,f:function(k){return k;}},{n:'tỉ số diện tích = k²',c:OR,f:function(k){return k*k;}}]};},
 pythagoras:function(c,p){return{t:'fn',title:'Cạnh huyền BC = √(AB² + AC²) khi AB thay đổi (AC = '+fx(p.b)+')',xl:'AB',yl:'độ dài',x0:0,x1:4,mx:p.a,fs:[{n:'BC',c:BL,f:function(a){return Math.sqrt(a*a+p.b*p.b);}},{n:'AB + AC',c:GY,dash:1,f:function(a){return a+p.b;}}]};},
 homothety:function(c,p){return{t:'fn',title:'Tỉ số đồng dạng k và tỉ số diện tích k²',xl:'k',yl:'tỉ số',x0:.3,x1:2.5,mx:p.k,fs:[{n:'M\'N\' : MN = k',c:BL,f:function(k){return k;}},{n:'diện tích = k²',c:OR,f:function(k){return k*k;}}]};},
 pyr3:function(c,p){return pyr(p,3);},
 pyr4:function(c,p){return pyr(p,4);},
 interest:function(c,p){var r=p.r/100;return{t:'fn',title:'Số tiền sau n năm (triệu đồng): lãi kép và lãi đơn',xl:'n (năm)',yl:'triệu',x0:0,x1:10,mx:p.n,fs:[{n:'lãi kép',c:BL,f:function(n){return p.A*Math.pow(1+r,n);}},{n:'lãi đơn',c:OR,f:function(n){return p.A*(1+n*r);}}]};},
 heights:function(c,p){return{t:'fn',title:'Độ dài bóng theo góc nắng',xl:'góc nắng (độ)',yl:'m',x0:20,x1:70,mx:p.g,fs:[{n:'bóng cây',c:GR,f:function(g){return p.H/Math.tan(g*DEG);}},{n:'bóng cọc',c:OR,f:function(g){return p.s/Math.tan(g*DEG);}}]};}
};
function pyr(p,n){var a=p.a,S=n===4?a*a:Math.sqrt(3)/4*a*a,r=n===4?a/2:a/(2*Math.sqrt(3)),per=n*a/2;
  return{t:'fn',title:'Thể tích và diện tích xung quanh theo chiều cao h (cạnh đáy a = '+fx(a)+')',xl:'h',yl:'',x0:.5,x1:5,mx:p.h,fs:[{n:'V = S·h : 3',c:BL,f:function(h){return S*h/3;}},{n:'Sxq = p·d',c:OR,f:function(h){return per*Math.sqrt(h*h+r*r);}}]};}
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
