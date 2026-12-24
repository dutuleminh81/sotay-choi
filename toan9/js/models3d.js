/* Mô hình 3D tương tác cho Toán 9 — three.js (đóng gói sẵn trong vendor/three) */
(function(){
'use strict';
var T=window.THREE;
var C={a:0x4f8cff,b:0xff9f43,c:0x2ecc71,d:0xe056fd,e:0xf6d55c,f:0x48dbfb,red:0xff5e57,w:0xeeeeee,g:0x8395a7,dark:0x2f3b52};
function glOK(){try{var c=document.createElement('canvas');return !!(window.WebGLRenderingContext&&(c.getContext('webgl2')||c.getContext('webgl')));}catch(e){return false;}}
function f2(x){return (Math.round(x*100)/100).toString().replace('.',',');}
function f1(x){return (Math.round(x*10)/10).toString().replace('.',',');}
function deg(r){return r*180/Math.PI;}
function v(x,y,z){return new T.Vector3(x,y||0,z||0);}
function P(x,z){return new T.Vector3(x,0,z);} // điểm trên mặt phẳng
function dist(a,b){return a.distanceTo(b);}
function angAt(p,a,b){var u=a.clone().sub(p),w=b.clone().sub(p);return u.angleTo(w);}

/* Tạo bộ công cụ dựng mô hình (dùng chung cho khung 3D trong bài và cho Sách 3D).
   env: {scene, root, cam, ctrl, canvas, ctl, info, hint} */
function makeCtx(M,env){
  var root=env.root,cam=env.cam,ctrl=env.ctrl,cv=env.canvas,ctl=env.ctl,info=env.info,hint=env.hint;
  var ctx={T:T,scene:env.scene,root:root,cam:cam,ctrl:ctrl,R:env.R,el:env.el,params:{},handles:[],ticks:[],auto:false,model:M};
  ctx.home={p:v(0,8,10),t:v(0,0,0)};
  ctx.view=function(p,t){ctx.home={p:p,t:t||v(0,0,0)};if(env.onView)env.onView(ctx.home);};
  function km(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$',right:'$',display:false}],throwOnError:false});}
  ctx.info=function(h){info.innerHTML=h.replace(/\$[^$]*\$/g,function(m){return m.replace(/(\d),(\d)/g,'$1{,}$2');});km(info);};
  ctx.hint=function(h){ctx.hintText=h;hint.innerHTML='💡 Thử xem: '+h;km(hint);};
  ctx.slider=function(name,label,min,max,step,val,cb){
    ctx.params[name]=val;
    var w=document.createElement('label'); w.innerHTML=label+' <input type="range" min="'+min+'" max="'+max+'" step="'+step+'" value="'+val+'"> <b></b>';
    var inp=w.querySelector('input'),out=w.querySelector('b'); out.textContent=f2(val);
    inp.oninput=function(){ctx.params[name]=+inp.value;out.textContent=f2(+inp.value);(cb||ctx.rebuild)();};
    ctl.appendChild(w); return inp;
  };
  ctx.button=function(label,cb){var b=document.createElement('button');b.textContent=label;b.onclick=function(){cb(b);};ctl.appendChild(b);return b;};
  ctx.mat=function(c,o){return new T.MeshStandardMaterial(Object.assign({color:c,roughness:.55,metalness:.05},o||{}));};
  ctx.box=function(w,h,d,c,pos,o){var m=new T.Mesh(new T.BoxGeometry(w,h,d),ctx.mat(c,o));if(pos)m.position.copy(pos);var e=new T.LineSegments(new T.EdgesGeometry(m.geometry),new T.LineBasicMaterial({color:0x0b0f18}));m.add(e);m.castShadow=true;root.add(m);return m;};
  ctx.rod=function(a,b,c,r){var d=b.clone().sub(a),L=d.length();if(L<1e-6)return null;var m=new T.Mesh(new T.CylinderGeometry(r||.04,r||.04,L,10),ctx.mat(c||C.w));m.position.copy(a).add(b).multiplyScalar(.5);m.quaternion.setFromUnitVectors(v(0,1,0),d.normalize());m.castShadow=true;root.add(m);return m;};
  ctx.dash=function(a,b,c){var g=new T.BufferGeometry().setFromPoints([a,b]);var l=new T.Line(g,new T.LineDashedMaterial({color:c||C.w,dashSize:.15,gapSize:.1}));l.computeLineDistances();root.add(l);return l;};
  ctx.ball=function(p,c,r){var m=new T.Mesh(new T.SphereGeometry(r||.1,16,12),ctx.mat(c||C.w));m.position.copy(p);m.castShadow=true;root.add(m);return m;};
  ctx.poly=function(pts,c,h,y,o){var s=new T.Shape();pts.forEach(function(p,i){i?s.lineTo(p.x,-p.z):s.moveTo(p.x,-p.z);});var g=new T.ExtrudeGeometry(s,{depth:h||.05,bevelEnabled:false});g.rotateX(-Math.PI/2);var m=new T.Mesh(g,ctx.mat(c,Object.assign({transparent:true,opacity:.75,side:T.DoubleSide},o||{})));m.position.y=y||0;root.add(m);return m;};
  ctx.mesh=function(geo,c,o){var m=new T.Mesh(geo,ctx.mat(c,o));m.castShadow=true;root.add(m);return m;};
  ctx.label=function(text,p,c,size){var cvs=document.createElement('canvas'),g=cvs.getContext('2d');var fs=48;g.font='bold '+fs+'px system-ui,sans-serif';var w=Math.ceil(g.measureText(text).width)+16;cvs.width=w;cvs.height=fs+16;g.font='bold '+fs+'px system-ui,sans-serif';g.fillStyle=c||'#ffffff';g.strokeStyle='rgba(0,0,0,.8)';g.lineWidth=6;g.textBaseline='middle';g.strokeText(text,8,cvs.height/2);g.fillText(text,8,cvs.height/2);var tx=new T.CanvasTexture(cvs);tx.colorSpace=T.SRGBColorSpace;var sp=new T.Sprite(new T.SpriteMaterial({map:tx,depthTest:false}));var s=(size||.45);sp.scale.set(s*w/cvs.height,s,1);sp.position.copy(p);sp.renderOrder=10;root.add(sp);return sp;};
  ctx.clear=function(){root.traverse(function(o){if(o===root)return;if(o.geometry)o.geometry.dispose();if(o.material){if(o.material.map)o.material.map.dispose();o.material.dispose();}});root.clear();};
  ctx.rebuild=function(){ctx.clear();M.build(ctx,ctx.params);};
  ctx.reset=function(){if(M.reset)M.reset(ctx);ctx.rebuild();};
  /* điểm kéo được trên mặt phẳng y=0 của mô hình (tính trong hệ tọa độ của root) */
  ctx.points=[];
  ctx.draggable=function(arr,onmove){ctx.points=arr;ctx.onmove=onmove;};
  var ray=new T.Raycaster(),mouse=new T.Vector2(),plane=new T.Plane(v(0,1,0),0),drag=-1,inv=new T.Matrix4();
  function setMouse(e){var r=cv.getBoundingClientRect();mouse.set((e.clientX-r.left)/r.width*2-1,-(e.clientY-r.top)/r.height*2+1);ray.setFromCamera(mouse,cam);root.updateMatrixWorld();inv.copy(root.matrixWorld).invert();ray.ray.applyMatrix4(inv);}
  function down(e){if(!ctx.points.length)return;setMouse(e);var best=-1,bd=.5;ctx.points.forEach(function(p,i){var d=ray.ray.distanceToPoint(p);if(d<bd){bd=d;best=i;}});if(best>=0){drag=best;ctrl.enabled=false;cv.setPointerCapture(e.pointerId);e.stopPropagation();}}
  function move(e){if(drag<0)return;setMouse(e);var q=new T.Vector3();if(ray.ray.intersectPlane(plane,q)){q.x=Math.max(-7,Math.min(7,q.x));q.z=Math.max(-5,Math.min(5,q.z));ctx.points[drag].copy(q);ctx.onmove&&ctx.onmove(drag);ctx.rebuild();}}
  function up(){if(drag>=0){drag=-1;ctrl.enabled=ctx.ctrlWanted!==false;}}
  cv.addEventListener('pointerdown',down,true);cv.addEventListener('pointermove',move);cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
  ctx.start=function(){M.setup(ctx);ctx.rebuild();};
  ctx.destroy=function(){cv.removeEventListener('pointerdown',down,true);cv.removeEventListener('pointermove',move);cv.removeEventListener('pointerup',up);cv.removeEventListener('pointercancel',up);ctx.clear();ctx.ticks=[];ctl.innerHTML='';info.innerHTML='';hint.innerHTML='';};
  return ctx;
}

function mount(el,key){
  var M=MODELS[key]; if(!M||!el) return null;
  el.className='m3d';
  if(!T||!glOK()){el.innerHTML='<div class="nogl">Máy hoặc trình duyệt này chưa bật được đồ họa 3D (WebGL). Phần lý thuyết và bài tập vẫn dùng bình thường.</div>';return null;}
  el.innerHTML='<div class="info"></div><canvas></canvas><div class="ctl"></div><div class="hint"></div>';
  var cv=el.querySelector('canvas');
  var R;
  try{R=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});}catch(e){el.innerHTML='<div class="nogl">Không khởi tạo được đồ họa 3D trên máy này. Phần còn lại của bài vẫn dùng bình thường.</div>';return null;}
  R.setPixelRatio(window.T8SET&&T8SET.get('q3d')==='low'?1:Math.min(window.devicePixelRatio||1,2));
  var scene=new T.Scene(); scene.background=new T.Color(0x0f1626);
  var cam=new T.PerspectiveCamera(45,1,0.1,500);
  scene.add(new T.HemisphereLight(0xffffff,0x334466,1.6));
  var dl=new T.DirectionalLight(0xffffff,1.6); dl.position.set(5,10,7); scene.add(dl);
  var ctrl=new T.OrbitControls(cam,cv); ctrl.enableDamping=true;
  var root=new T.Group(); scene.add(root);
  var grid=new T.GridHelper(20,20,0x2c3a58,0x1e2940); grid.position.y=-0.01; scene.add(grid);
  var ctx=makeCtx(M,{scene:scene,root:root,cam:cam,ctrl:ctrl,R:R,el:el,canvas:cv,ctl:el.querySelector('.ctl'),info:el.querySelector('.info'),hint:el.querySelector('.hint'),
    onView:function(h){cam.position.copy(h.p);ctrl.target.copy(h.t);ctrl.update();}});
  ctx.view(v(0,8,10));
  ctx.button('⟲ Đặt lại',function(){ctx.view(ctx.home.p,ctx.home.t);ctx.reset();});
  ctx.button('🔄 Tự xoay',function(b){ctrl.autoRotate=!ctrl.autoRotate;b.style.background=ctrl.autoRotate?'#2c6bed':'';});
  function size(){var w=cv.clientWidth||600,h=cv.clientHeight||400;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();}
  var ro=window.ResizeObserver?new ResizeObserver(size):null; if(ro)ro.observe(cv); size();
  var last=performance.now();
  ctx.start();
  R.setAnimationLoop(function(t){var dt=Math.min(.05,(t-last)/1000);last=t;ctx.ticks.forEach(function(f){f(dt);});ctrl.update();R.render(scene,cam);});
  ctx.dispose=function(){R.setAnimationLoop(null);if(ro)ro.disconnect();ctx.clear();ctrl.dispose();R.dispose();try{R.forceContextLoss();}catch(e){}};
  return ctx;
}

/* ---------- Mô hình hình học phẳng: tiện ích ---------- */
function drawPoly(ctx,pts,names,c){
  ctx.poly(pts,c||C.a,.04);
  for(var i=0;i<pts.length;i++){ctx.rod(pts[i],pts[(i+1)%pts.length],C.w,.04);}
  pts.forEach(function(p,i){ctx.ball(p,C.e,.13);if(names)ctx.label(names[i],p.clone().add(p.clone().sub(centroid(pts)).setLength(.45)).setY(.3));});
}
function centroid(pts){var c=v(0,0,0);pts.forEach(function(p){c.add(p);});return c.multiplyScalar(1/pts.length);}
function lerp(a,b,t){return a.clone().lerp(b,t);}
function convex(p){var s=0;for(var i=0;i<p.length;i++){var a=p[i],b=p[(i+1)%p.length],c=p[(i+2)%p.length];var cr=(b.x-a.x)*(c.z-b.z)-(b.z-a.z)*(c.x-b.x);if(Math.abs(cr)<1e-9)continue;var sg=cr>0?1:-1;if(!s)s=sg;else if(s!==sg)return false;}return true;}
function mark(ok){return ok?'✓':'✗';}

var MODELS={};

function plot(c,f,x0,x1,col,skip){var pts=[],segs=[];for(var x=x0;x<=x1+1e-9;x+=.02){var y=f(x);if(!isFinite(y)||Math.abs(y)>6||(skip&&skip(x))){if(pts.length>1)segs.push(pts);pts=[];continue;}pts.push(P(x,-y));}if(pts.length>1)segs.push(pts);segs.forEach(function(s){c.mesh(new T.TubeGeometry(new T.CatmullRomCurve3(s),s.length,.04,6,false),col);});}
function axes(c,s){s=s||6;c.rod(P(-s,0),P(s,0),C.g,.025);c.rod(P(0,-5),P(0,5),C.g,.025);c.label('x',P(s,.4).setY(.3),'#aab');c.label('y',P(.4,-5).setY(.3),'#aab');for(var i=-s;i<=s;i++)if(i)c.label(String(i),P(i,.35).setY(.05),'#889',.28);for(i=-4;i<=4;i++)if(i)c.label(String(i),P(-.35,-i).setY(.05),'#889',.28);}
/* ---------- tiện ích Toán 9 ---------- */
var PI=Math.PI,RAD=PI/180;
function sgn(x,s,first){if(Math.abs(x)<1e-9)return '';var a=Math.abs(x);return (x<0?'-':(first?'':'+'))+(a===1&&s?'':f2(a))+s;}
function ax2(a,b,c){return (sgn(a,'x^2',true)+sgn(b,'x',!a)+sgn(c,'',!a&&!b))||'0';}
function pol(r,t,y){return v(r*Math.cos(t),y||0,-r*Math.sin(t));} // góc t đo ngược chiều kim đồng hồ khi nhìn từ trên xuống
function curve(c,pts,col,w,closed){if(pts.length<2)return null;return c.mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,!!closed),Math.max(24,pts.length),w||.045,6,!!closed),col);}
function arc(c,O,r,t0,t1,col,w,y){var pts=[],n=Math.max(4,Math.ceil(Math.abs(t1-t0)/.08));for(var i=0;i<=n;i++)pts.push(O.clone().add(pol(r,t0+(t1-t0)*i/n,y||0)));return curve(c,pts,col,w);}
function ring(c,O,r,col,w,y){var pts=[];for(var i=0;i<64;i++)pts.push(O.clone().add(pol(r,i/64*2*PI,y||0)));return curve(c,pts,col,w,true);}
function disk(c,O,r,col,op,h){var m=c.mesh(new T.CylinderGeometry(r,r,h||.04,64),col,{transparent:true,opacity:op==null?.35:op});m.position.copy(O);m.position.y+=(h||.04)/2;return m;}
function wedge(c,O,r0,r1,t0,t1,col,h,op){var s=new T.Shape(),n=48,i,a;for(i=0;i<=n;i++){a=t0+(t1-t0)*i/n;if(i)s.lineTo(r1*Math.cos(a),r1*Math.sin(a));else s.moveTo(r1*Math.cos(a),r1*Math.sin(a));}
 if(r0>0)for(i=n;i>=0;i--){a=t0+(t1-t0)*i/n;s.lineTo(r0*Math.cos(a),r0*Math.sin(a));}else s.lineTo(0,0);
 var g=new T.ExtrudeGeometry(s,{depth:h||.06,bevelEnabled:false});g.rotateX(-PI/2);var m=c.mesh(g,col,{transparent:true,opacity:op==null?.7:op,side:T.DoubleSide});m.position.copy(O);return m;}
function pt(c,p,name,col,dx,dz){c.ball(p,col||C.e,.13);if(name)c.label(name,p.clone().add(P(dx==null?.35:dx,dz==null?-.35:dz)).setY(p.y+.3));}
function right(c,p,u,w,s){s=s||.3;u=u.clone().normalize().multiplyScalar(s);w=w.clone().normalize().multiplyScalar(s);var a=p.clone().add(u),b=a.clone().add(w),d=p.clone().add(w);c.rod(a,b,C.red,.025);c.rod(b,d,C.red,.025);}
function numline(c,a,b,z,step){z=z||0;c.rod(v(a-.4,0,z),v(b+.6,0,z),C.w,.035);var h=c.mesh(new T.ConeGeometry(.12,.35,12),C.w);h.rotation.z=-PI/2;h.position.set(b+.75,0,z);for(var i=Math.ceil(a);i<=b;i+=step||1){c.rod(v(i,0,z-.13),v(i,0,z+.13),C.w,.025);c.label(String(i).replace('-','−'),v(i,.05,z+.5),'#cdd6ea',.34);}}
function hole(c,p,col,open){if(open){var r=c.mesh(new T.TorusGeometry(.16,.045,10,28),col);r.rotation.x=PI/2;r.position.copy(p);}else c.ball(p,col,.18);}
/* Chỉ vẽ phần đường thẳng ax+by=c nằm trong khung |x|≤6, |y|≤5 */
function eqline(c,a,b,k,col){var pts=[];if(Math.abs(b)>1e-9){[-6,6].forEach(function(x){var y=(k-a*x)/b;if(Math.abs(y)<=5)pts.push([x,y]);});}if(Math.abs(a)>1e-9){[-5,5].forEach(function(y){var x=(k-b*y)/a;if(Math.abs(x)<=6)pts.push([x,y]);});}
 if(pts.length<2)return;var A=pts[0],B=null;pts.forEach(function(q){if(!B||Math.hypot(q[0]-A[0],q[1]-A[1])>Math.hypot(B[0]-A[0],B[1]-A[1]))B=q;});c.rod(P(A[0],-A[1]),P(B[0],-B[1]),col,.05);}
function eqs(a,b,k){return ((sgn(a,'x',true)+sgn(b,'y',!a))||'0')+'='+f2(k);}
function T3(c,A,B,C_,names,col){drawPoly(c,[A,B,C_],names,col);}
function nCk(n,k){var r=1;for(var i=1;i<=k;i++)r=r*(n-k+i)/i;return r;}

/* ===== Chương I. Hệ hai phương trình bậc nhất hai ẩn ===== */
MODELS.lineeq={
 setup:function(c){c.view(v(0,13,.01));c.slider('a','a',-3,3,1,1);c.slider('b','b',-3,3,1,2);c.slider('k','c',-6,6,1,4);c.slider('x','x₀',-5,5,.5,0);c.slider('y','y₀',-4,4,.5,1);
  c.hint('chỉnh $x_0$, $y_0$ để điểm vàng nằm đúng trên đường thẳng: khi đó $(x_0;y_0)$ là một nghiệm. Phương trình có vô số nghiệm.');},
 build:function(c,p){axes(c);var ok0=p.a||p.b;if(ok0)eqline(c,p.a,p.b,p.k,C.a);var val=p.a*p.x+p.b*p.y,ok=ok0&&Math.abs(val-p.k)<1e-9;
  c.ball(P(p.x,-p.y),ok?C.c:C.e,.17);c.dash(P(p.x,0),P(p.x,-p.y),C.e);c.dash(P(0,-p.y),P(p.x,-p.y),C.e);
  c.info(!ok0?'$a=b=0$: không phải phương trình bậc nhất hai ẩn.':'$'+eqs(p.a,p.b,p.k)+'$<br>Tại $('+f1(p.x)+';'+f1(p.y)+')$: vế trái $='+f2(val)+'$ '+(ok?'$=c$ — <b>là nghiệm ✓</b>':'$\\ne'+f2(p.k)+'$ — không là nghiệm'));}
};
MODELS.system={
 setup:function(c){c.view(v(0,13,.01));c.slider('a1','a₁',-3,3,1,1);c.slider('b1','b₁',-3,3,1,1);c.slider('c1','c₁',-6,6,1,3);c.slider('a2','a₂',-3,3,1,2);c.slider('b2','b₂',-3,3,1,-1);c.slider('c2','c₂',-6,6,1,0);
  c.hint('nghiệm của hệ là giao điểm hai đường thẳng. Cho $a_1,b_1$ tỉ lệ với $a_2,b_2$: hai đường song song (vô nghiệm) hoặc trùng nhau (vô số nghiệm).');},
 build:function(c,p){axes(c);var bad=!(p.a1||p.b1)||!(p.a2||p.b2);if(p.a1||p.b1)eqline(c,p.a1,p.b1,p.c1,C.a);if(p.a2||p.b2)eqline(c,p.a2,p.b2,p.c2,C.b);
  var D=p.a1*p.b2-p.a2*p.b1,st;if(bad)st='Mỗi phương trình cần có $a$ hoặc $b$ khác $0$.';
  else if(D){var x=(p.c1*p.b2-p.c2*p.b1)/D,y=(p.a1*p.c2-p.a2*p.c1)/D;if(Math.abs(x)<=6&&Math.abs(y)<=5){c.ball(P(x,-y),C.e,.18);c.dash(P(x,0),P(x,-y),C.e);c.dash(P(0,-y),P(x,-y),C.e);}st='Nghiệm duy nhất $(x;y)=('+f2(x)+';'+f2(y)+')$';}
  else st=(Math.abs(p.a1*p.c2-p.a2*p.c1)<1e-9&&Math.abs(p.b1*p.c2-p.b2*p.c1)<1e-9)?'Hai đường thẳng trùng nhau: <b>vô số nghiệm</b>':'Hai đường thẳng song song: <b>vô nghiệm</b>';
  c.info('<span style="color:#4f8cff">$'+eqs(p.a1,p.b1,p.c1)+'$</span> &nbsp; <span style="color:#ff9f43">$'+eqs(p.a2,p.b2,p.c2)+'$</span><br>'+st);}
};
function car(c,x,z,col,dir){c.box(1,.35,.55,col,v(x,.35,z));c.box(.5,.28,.5,C.w,v(x-.05*dir,.66,z));[-.3,.3].forEach(function(d){[-.28,.28].forEach(function(e){var w=c.mesh(new T.CylinderGeometry(.14,.14,.08,16),0x222222);w.rotation.x=PI/2;w.position.set(x+d,.14,z+e);});});}
MODELS.meet={
 setup:function(c){c.view(v(0,7,9),v(0,0,0));c.slider('x','Tốc độ xe A (km/h)',20,80,5,50);c.slider('y','Tốc độ xe B (km/h)',20,80,5,40);c.slider('s','Quãng đường (km)',60,300,10,180);c.slider('t','Thời gian (giờ)',0,4,.05,1);
  c.hint('kéo thời gian tới lúc hai xe gặp nhau: tổng quãng đường hai xe đi được đúng bằng $AB$, tức $xt+yt=s$.');},
 build:function(c,p){var L=10,k=L/p.s,tg=p.s/(p.x+p.y),t=Math.min(p.t,tg),xa=-5+p.x*t*k,xb=5-p.y*t*k;
  c.box(L+1.6,.05,2,0x3b4352,v(0,0,0));c.box(p.x*t*k+.01,.06,.3,C.a,v(-5+p.x*t*k/2,.04,.75));c.box(p.y*t*k+.01,.06,.3,C.b,v(5-p.y*t*k/2,.04,.75));
  car(c,xa,-.35,C.a,1);car(c,xb,.2,C.b,-1);c.label('A',v(-5,1.3,-.9));c.label('B',v(5,1.3,-.9));
  c.info('Xe A đi $'+f1(p.x*t)+'$ km, xe B đi $'+f1(p.y*t)+'$ km; tổng $='+f1((p.x+p.y)*t)+'$ / $'+p.s+'$ km<br>'+(p.t>=tg-1e-9?'<b>Hai xe đã gặp nhau</b> sau $\\frac{s}{x+y}='+f2(tg)+'$ giờ':'Còn cách nhau $'+f1(p.s-(p.x+p.y)*t)+'$ km'));}
};
/* ===== Chương II ===== */
MODELS.prodzero={
 setup:function(c){c.view(v(0,9,8));c.slider('a','a',-3,3,1,2);c.slider('b','b',-3,3,1,-1);c.slider('x','x',-4,4,.1,3.5);
  c.hint('tích $(x-a)(x-b)$ là diện tích (có dấu) của hình chữ nhật. Diện tích bằng $0$ đúng khi một cạnh bằng $0$: $x=a$ hoặc $x=b$.');},
 build:function(c,p){var u=p.x-p.a,w=p.x-p.b,pr=u*w,zero=Math.abs(pr)<1e-9;numline(c,-4,4,3.2);c.ball(v(p.x,0,3.2),C.e,.17);hole(c,v(p.a,0,3.2),C.b);hole(c,v(p.b,0,3.2),C.c);c.label('x',v(p.x,.55,3.2),'#f6d55c',.4);
  var W=Math.max(.04,Math.abs(u)*.8),D=Math.max(.04,Math.abs(w)*.55);c.box(W,.25,D,zero?C.e:pr>0?C.a:C.red,v(0,.13,.2),{transparent:true,opacity:.85});
  c.label('|x − a| = '+f1(Math.abs(u)),v(0,.7,.2+D/2+.3),'#ffcf9a',.4);c.label('|x − b| = '+f1(Math.abs(w)),v(W/2+1.1,.5,.2),'#a8f0c2',.4);
  c.info('$(x'+(p.a>0?'-':'+')+Math.abs(p.a)+')(x'+(p.b>0?'-':'+')+Math.abs(p.b)+')='+f2(pr)+'$ tại $x='+f1(p.x)+'$<br>'+(zero?'<b>Tích bằng $0$: $x='+f1(p.x)+'$ là nghiệm ✓</b>':'Nghiệm: $x='+p.a+'$'+(p.a!==p.b?' hoặc $x='+p.b+'$':'')));}
};
MODELS.ineq={
 setup:function(c){c.view(v(0,7,9),v(0,0,.8));c.slider('a','a',-3,3,.5,-1);c.slider('b','b',-3,3,.5,2);c.slider('m','Cộng c',-3,3,.5,0);c.slider('k','Nhân k',-2,2,.5,1);
  c.hint('cộng cùng một số: thứ tự giữ nguyên. Nhân với $k<0$: hai điểm đổi chỗ cho nhau, bất đẳng thức <b>đổi chiều</b>.');},
 build:function(c,p){numline(c,-6,6,-1.2);numline(c,-6,6,1.6);var a2=(p.a+p.m)*p.k,b2=(p.b+p.m)*p.k;function X(q){return Math.max(-6.4,Math.min(6.4,q));}
  c.ball(v(p.a,0,-1.2),C.a,.2);c.ball(v(p.b,0,-1.2),C.b,.2);c.label('a',v(p.a,.6,-1.2),'#8db7ff');c.label('b',v(p.b,.6,-1.2),'#ffcf9a');
  c.ball(v(X(a2),0,1.6),C.a,.2);c.ball(v(X(b2),0,1.6),C.b,.2);c.dash(v(p.a,0,-1.2),v(X(a2),0,1.6),C.a);c.dash(v(p.b,0,-1.2),v(X(b2),0,1.6),C.b);
  function r(x,y){return Math.abs(x-y)<1e-9?'=':x<y?'<':'>';}
  c.info('Ban đầu: $a='+f1(p.a)+r(p.a,p.b)+f1(p.b)+'=b$<br>$k(a+c)='+f2(a2)+r(a2,b2)+f2(b2)+'=k(b+c)$ '+(p.k<0&&p.a!==p.b?'— nhân số âm: <b>đổi chiều</b>':p.k>0?'— giữ chiều':p.k===0?'— nhân $0$: hai vế bằng nhau':''));}
};
MODELS.ineqsol={
 setup:function(c){c.view(v(0,7,9),v(0,0,.3));c.params.op=0;c.slider('a','a',-3,3,1,2);c.slider('b','b',-6,6,1,-4);c.slider('x','Thử x',-6,6,.5,3);c.button('Đổi dấu > ≥ < ≤',function(){c.params.op=(c.params.op+1)%4;c.rebuild();});
  c.hint('phần trục số tô màu là tập các giá trị $x$ thỏa mãn. Đổi $a$ sang số âm và quan sát chiều của bất phương trình khi chia hai vế.');},
 build:function(c,p){var ops=['>','\\ge','<','\\le'],inv=[2,3,0,1],o=p.op,eq=o%2===1;numline(c,-6,6);
  var f=function(x){var y=p.a*x+p.b;return o===0?y>1e-9:o===1?y>=-1e-9:o===2?y<-1e-9:y<=1e-9;},txt;
  if(!p.a){txt='$a=0$: không phải bất phương trình bậc nhất.';}
  else{var x0=-p.b/p.a,dir=(o<2)===(p.a>0)?1:-1,e=dir>0?6.4:-6.4;if((dir>0&&x0<6.4)||(dir<0&&x0>-6.4)){var s=Math.max(-6.4,Math.min(6.4,x0));if(Math.abs(e-s)>.01)c.box(Math.abs(e-s),.12,.3,C.c,v((e+s)/2,.02,0),{transparent:true,opacity:.6});}
   if(Math.abs(x0)<=6.4)hole(c,v(x0,.08,0),C.b,!eq);txt='$x'+ops[p.a>0?o:inv[o]]+f2(x0)+'$'+(p.a<0?' (chia cho số âm nên đổi chiều)':'');}
  c.ball(v(p.x,.5,0),f(p.x)?C.c:C.red,.2);c.label('x',v(p.x,1.1,0));
  c.info('$'+(ax2(0,p.a,p.b))+ops[o]+'0$ &nbsp;⇔&nbsp; '+txt+'<br>Thử $x='+f1(p.x)+'$: vế trái $='+f2(p.a*p.x+p.b)+'$ '+(f(p.x)?'— <b>thỏa mãn ✓</b>':'— không thỏa mãn'));}
};
/* ===== Chương III ===== */
MODELS.sqrt={
 setup:function(c){c.view(v(0,9,7));c.slider('A','Diện tích a',0,25,.5,9);c.hint('hình vuông có diện tích $a$ thì cạnh bằng $\\sqrt a$. Kéo $a$ gấp $4$ lần: cạnh chỉ gấp $2$ lần.');},
 build:function(c,p){var s=Math.sqrt(p.A);if(s>0){c.box(s,.2,s,C.a,v(0,.1,0),{transparent:true,opacity:.85});for(var i=1;i<s;i++){c.rod(v(-s/2+i,.22,-s/2),v(-s/2+i,.22,s/2),C.w,.015);c.rod(v(-s/2,.22,-s/2+i),v(s/2,.22,-s/2+i),C.w,.015);}}
  c.label('√a = '+f2(s),v(0,.4,s/2+.5),'#f6d55c');c.label('S = '+f1(p.A),v(0,.6,0));
  c.info('$a='+f1(p.A)+'$ &nbsp; $\\sqrt a='+f2(s)+'$ (căn bậc hai số học)<br>Căn bậc hai của $a$: '+(p.A?'$'+f2(s)+'$ và $-'+f2(s)+'$':'chỉ có $0$'));}
};
MODELS.sqrtmul={
 setup:function(c){c.view(v(0,10,7));c.slider('a','a',1,9,.5,4);c.slider('b','b',1,9,.5,9);
  c.hint('hình chữ nhật cạnh $\\sqrt a$ và $\\sqrt b$ có diện tích $\\sqrt a\\cdot\\sqrt b$, luôn đúng bằng $\\sqrt{ab}$. Còn $\\sqrt{a+b}$ thì nhỏ hơn $\\sqrt a+\\sqrt b$.');},
 build:function(c,p){var x=Math.sqrt(p.a),y=Math.sqrt(p.b);c.box(x,.2,x,C.a,v(-3.6,.1,1.6-x/2),{transparent:true,opacity:.8});c.box(y,.2,y,C.b,v(-3.6+x/2+.3+y/2,.1,1.6-y/2),{transparent:true,opacity:.8});c.box(x,.2,y,C.c,v(3.4,.1,1.6-y/2));
  c.label('S = a',v(-3.6,.6,1.6-x/2));c.label('S = b',v(-3.6+x/2+.3+y/2,.6,1.6-y/2));c.label('√a',v(3.4,.4,2.1));c.label('√b',v(3.4+x/2+.5,.4,1.6-y/2));
  c.info('$\\sqrt a\\cdot\\sqrt b='+f2(x)+'\\cdot'+f2(y)+'='+f2(x*y)+'$; &nbsp; $\\sqrt{ab}=\\sqrt{'+f2(p.a*p.b)+'}='+f2(Math.sqrt(p.a*p.b))+'$ ✓<br>$\\sqrt a+\\sqrt b='+f2(x+y)+'\\ne\\sqrt{a+b}='+f2(Math.sqrt(p.a+p.b))+'$');}
};
MODELS.spiral={
 setup:function(c){c.view(v(0,9,7),v(0,0,0));c.slider('n','Số tam giác',1,16,1,8);c.slider('h','Nâng bậc',0,.4,.02,.12);
  c.hint('mỗi tam giác vuông có một cạnh góc vuông bằng $1$; các cạnh huyền lần lượt là $\\sqrt2,\\sqrt3,\\sqrt4,\\dots$');},
 build:function(c,p){var O=P(0,0),t=0,A=pol(1,0),cols=[C.a,C.b,C.c,C.d,C.f],k=.95;for(var i=1;i<=p.n;i++){var t2=t+Math.atan(1/Math.sqrt(i)),B=pol(Math.sqrt(i+1),t2),A1=pol(Math.sqrt(i),t);
   c.poly([O,A1.clone().multiplyScalar(k),B.clone().multiplyScalar(k)],cols[i%5],.05+p.h*i,0,{opacity:.85});c.label('√'+(i+1),B.clone().multiplyScalar(1.13).setY(p.h*i+.2),'#fff',.38);t=t2;}
  c.info('Cạnh huyền thứ $'+p.n+'$: $\\sqrt{(\\sqrt{'+p.n+'})^2+1^2}=\\sqrt{'+(p.n+1)+'}\\approx'+f2(Math.sqrt(p.n+1))+'$<br>'+simp(p.n+1));}
};
function simp(n){var k=Math.floor(Math.sqrt(n));for(;k>1;k--)if(n%(k*k)===0)break;var m=n/(k*k);return k>1?'Đưa thừa số ra ngoài: $\\sqrt{'+n+'}='+(m===1?k:k+'\\sqrt{'+m+'}')+'$':'$\\sqrt{'+n+'}$ không đưa được thừa số nào ra ngoài dấu căn.';}
MODELS.cbrt={
 setup:function(c){c.view(v(6,5,7),v(0,1.2,0));c.slider('V','Thể tích a',1,64,1,27);c.hint('khối lập phương có thể tích $a$ thì cạnh bằng $\\sqrt[3]a$. Thử các số $1$, $8$, $27$, $64$.');},
 build:function(c,p){var s=Math.cbrt(p.V);c.box(s,s,s,C.a,v(0,s/2,0),{transparent:true,opacity:.6});var r=Math.round(s);if(Math.abs(r-s)<1e-6&&r>1)for(var i=0;i<=r;i++)for(var j=0;j<=r;j++){c.rod(v(-s/2+i,j,s/2+.01),v(-s/2+i,Math.min(j+1,r),s/2+.01),C.w,.012);c.rod(v(-s/2+Math.min(i,r-1),j,s/2+.01),v(-s/2+Math.min(i+1,r),j,s/2+.01),C.w,.012);}
  c.label('∛a = '+f2(s),v(0,.2,s/2+.7),'#f6d55c');
  c.info('$a='+p.V+'$ &nbsp; $\\sqrt[3]a='+f2(s)+'$ &nbsp; $(\\sqrt[3]a)^3=a$<br>$\\sqrt[3]{-'+p.V+'}=-'+f2(s)+'$ (căn bậc ba của số âm là số âm)');}
};
/* ===== Chương IV ===== */
MODELS.trig={
 setup:function(c){c.view(v(0,10,5));c.slider('g','Góc α (độ)',5,85,1,35);c.slider('r','Cạnh huyền',3,7,.1,6);
  c.hint('đổi cạnh huyền: các tỉ số không đổi, chỉ phụ thuộc góc $\\alpha$. Góc tăng: $\\sin$, $\\tan$ tăng; $\\cos$, $\\cot$ giảm.');},
 build:function(c,p){var a=p.g*RAD,x=p.r*Math.cos(a),y=p.r*Math.sin(a),o=P(-x/2,y/2),B=o.clone(),A=o.clone().add(P(x,0)),C_=o.clone().add(P(x,-y));
  c.poly([B,A,C_],C.a,.05);c.rod(B,A,C.c,.06);c.rod(A,C_,C.b,.06);c.rod(B,C_,C.w,.06);right(c,A,P(-1,0),P(0,-1));wedge(c,B,0,.8,0,a,C.e,.09);
  pt(c,B,'B',C.e,-.4,.3);pt(c,A,'A',C.e,.4,.3);pt(c,C_,'C',C.e,.4,-.2);c.label('đối',lerp(A,C_,.5).add(P(.6,0)).setY(.3),'#ffcf9a',.42);c.label('kề',lerp(A,B,.5).add(P(0,.5)).setY(.3),'#a8f0c2',.42);c.label('huyền',lerp(B,C_,.5).add(P(-.5,-.4)).setY(.3),'#fff',.42);
  c.info('$\\sin\\alpha='+(Math.sin(a).toFixed(3).replace('.',','))+'$, $\\cos\\alpha='+Math.cos(a).toFixed(3).replace('.',',')+'$, $\\tan\\alpha='+Math.tan(a).toFixed(3).replace('.',',')+'$, $\\cot\\alpha='+(1/Math.tan(a)).toFixed(3).replace('.',',')+'$<br>$\\sin'+p.g+'^\\circ=\\cos'+(90-p.g)+'^\\circ$ (hai góc phụ nhau)');}
};
MODELS.tower={
 setup:function(c){c.view(v(1,6,12),v(0,2,0));c.slider('d','Cách chân tháp (m)',10,60,1,30);c.slider('g','Góc nâng (độ)',10,65,1,40);c.slider('h0','Giác kế cao (m)',0,2,.1,1.5);
  c.hint('chiều cao tháp $=$ khoảng cách $\\cdot\\tan$(góc nâng) $+$ chiều cao giác kế.');},
 build:function(c,p){var t=Math.tan(p.g*RAD),H=p.d*t+p.h0,k=Math.min(9/p.d,6/H),D=p.d*k,h=H*k,h0=p.h0*k,x0=-D/2,x1=D/2;
  c.box(D+3,.05,3,0x2f6b3f,v(0,-.03,0));var tw=c.mesh(new T.CylinderGeometry(.18,.5,h,6),0xc0563f);tw.position.set(x1,h/2,0);c.ball(v(x1,h,0),C.red,.12);
  if(h0>0)c.rod(v(x0,0,0),v(x0,h0,0),C.g,.06);c.ball(v(x0,h0,0),C.e,.13);c.dash(v(x0,h0,0),v(x1,h,0),C.e);c.dash(v(x0,h0,0),v(x1,h0,0),C.f);
  c.label(p.g+'°',v(x0+1.1,h0+.3,0),'#f6d55c',.42);c.label(p.d+' m',v(0,-.1,1.2),'#fff',.42);c.label('h',v(x1+.7,h/2,0));
  c.info('$h='+p.d+'\\cdot\\tan'+p.g+'^\\circ+'+f1(p.h0)+'\\approx'+f1(H)+'$ m');}
};
/* ===== Chương V ===== */
MODELS.circle9={
 setup:function(c){c.view(v(0,11,5));c.slider('r','Bán kính R',1,4,.1,3);c.pts=[P(1.5,-1),P(3.6,1.6)];c.draggable(c.pts);c.params.sym=0;c.button('Xem tính đối xứng',function(){c.params.sym=(c.params.sym+1)%3;c.rebuild();});
  c.hint('kéo hai điểm vàng: so sánh $OM$ với $R$ để biết điểm nằm trong, nằm trên hay nằm ngoài đường tròn.');},
 reset:function(c){c.pts.splice(0,2,P(1.5,-1),P(3.6,1.6));},
 build:function(c,p){var O=P(0,0);disk(c,O,p.r,C.a,.25);ring(c,O,p.r,C.a,.06);pt(c,O,'O',C.red);var t='';
  c.pts.forEach(function(q,i){var d=dist(q,O),n='MN'[i];c.dash(O,q,C.e);pt(c,q,n);t+='$O'+n+'='+f2(d)+(Math.abs(d-p.r)<.06?'\\approx':d<p.r?'&lt;':'>')+'R$: '+(Math.abs(d-p.r)<.06?'nằm trên':d<p.r?'nằm trong':'nằm ngoài')+(i?'':'; ');
   if(p.sym===1){var s=q.clone().negate();c.dash(O,s,C.d);pt(c,s,n+"'",C.d);}if(p.sym===2){var s2=P(-q.x,q.z);c.dash(q,s2,C.d);pt(c,s2,n+"'",C.d);}});
  if(p.sym===2)c.rod(P(0,-p.r-.7),P(0,p.r+.7),C.d,.03);
  c.info('$(O;R)$ với $R='+f1(p.r)+'$<br>'+t+(p.sym===1?'<br>Tâm đối xứng: tâm $O$':p.sym===2?'<br>Trục đối xứng: mọi đường thẳng qua tâm':''));}
};
MODELS.chord={
 setup:function(c){c.view(v(0,11,5));c.slider('r','Bán kính R',2,4,.1,3.5);c.slider('g','Góc ở tâm AOB (độ)',10,180,1,100);c.slider('q','Xoay dây',0,360,5,30);
  c.hint('dây $AB$ dài nhất khi góc ở tâm bằng $180^\\circ$: lúc đó $AB$ là đường kính. Kẻ $OH\\perp AB$ thì $H$ là trung điểm $AB$.');},
 build:function(c,p){var O=P(0,0),t0=p.q*RAD,g=p.g*RAD,A=pol(p.r,t0),B=pol(p.r,t0+g),H=lerp(A,B,.5);disk(c,O,p.r,C.a,.18);ring(c,O,p.r,C.g,.045);arc(c,O,p.r,t0,t0+g,C.b,.09);
  c.rod(A,B,C.c,.06);c.rod(O,A,C.w,.04);c.rod(O,B,C.w,.04);wedge(c,O,0,.7,t0,t0+g,C.e,.08);if(p.g<179)c.dash(O,H,C.red);pt(c,O,'O',C.red,-.3,.35);pt(c,A,'A');pt(c,B,'B',C.e,-.35,-.35);if(p.g<179)pt(c,H,'H',C.red);
  c.info('sđ cung nhỏ $AB=\\widehat{AOB}='+p.g+'^\\circ$; cung lớn $'+(360-p.g)+'^\\circ$<br>$AB=2R\\sin\\frac{\\widehat{AOB}}2='+f2(2*p.r*Math.sin(g/2))+'\\le2R='+f1(2*p.r)+'$; $OH='+f2(p.r*Math.cos(g/2))+'$');}
};
MODELS.sector={
 setup:function(c){c.view(v(0,10,6));c.params.ring=0;c.slider('R','Bán kính R',1.5,4,.1,3.5);c.slider('n','Số đo cung n°',10,360,5,120);c.slider('r','Bán kính trong r',.3,3.5,.1,1.5);c.button('Quạt ↔ Vành khuyên',function(){c.params.ring=1-c.params.ring;c.rebuild();});
  c.hint('độ dài cung và diện tích quạt đều tỉ lệ thuận với số đo cung $n$. Bấm nút để xem hình vành khuyên.');},
 build:function(c,p){var O=P(0,0);if(!p.ring){ring(c,O,p.R,C.g,.03);wedge(c,O,0,p.R,0,p.n*RAD,C.a,.25);arc(c,O,p.R,0,p.n*RAD,C.b,.09,.25);pt(c,O,'O',C.red,-.35,.3);c.label(p.n+'°',pol(p.R*.45,p.n*RAD/2,.7),'#f6d55c');
   c.info('Độ dài cung $l=\\frac{n}{180}\\pi R\\approx'+f2(p.n/180*PI*p.R)+'$<br>Diện tích quạt $S=\\frac{n}{360}\\pi R^2=\\frac{lR}2\\approx'+f2(p.n/360*PI*p.R*p.R)+'$');}
  else{var r=Math.min(p.r,p.R-.1);wedge(c,O,r,p.R,0,2*PI-.0001,C.c,.25);pt(c,O,'O',C.red);c.rod(v(0,.3,0),v(r,.3,0),C.e,.04);c.rod(v(0,.3,0),pol(p.R,1,.3),C.b,.04);c.label('r',v(r/2,.7,.3),'#f6d55c');c.label('R',pol(p.R*.6,1.2,.7),'#ffcf9a');
   c.info('Hình vành khuyên: $S=\\pi(R^2-r^2)=\\pi('+f2(p.R*p.R)+'-'+f2(r*r)+')\\approx'+f2(PI*(p.R*p.R-r*r))+'$');}}
};
MODELS.linecircle={
 setup:function(c){c.view(v(0,11,5));c.slider('r','Bán kính R',1,3,.1,2.5);c.slider('d','Khoảng cách d',0,4,.1,1.5);
  c.hint('kéo $d$ tới đúng bằng $R$: đường thẳng chỉ chạm đường tròn tại một điểm và vuông góc với bán kính tại đó (tiếp tuyến).');},
 build:function(c,p){var O=P(0,-.8),H=O.clone().add(P(0,p.d)),r=p.r,d=p.d,k=Math.abs(d-r)<.05?1:d<r?2:0;disk(c,O,r,C.a,.22);ring(c,O,r,C.a,.06);c.rod(H.clone().add(P(-5.5,0)),H.clone().add(P(5.5,0)),C.b,.05);
  if(d>.01){c.dash(O,H,C.e);right(c,H,P(1,0),P(0,-1),.25);}pt(c,O,'O',C.red);
  if(k===2){var s=Math.sqrt(r*r-d*d);pt(c,H.clone().add(P(-s,0)),'A',C.e,-.2,.45);pt(c,H.clone().add(P(s,0)),'B',C.e,.2,.45);}pt(c,H,'H',C.c,.3,.45);
  c.info('$d='+f1(d)+(k===1?'=':k?'<':'>')+f1(r)+'=R$<br>'+['Đường thẳng và đường tròn <b>không giao nhau</b> (0 điểm chung)','Đường thẳng <b>tiếp xúc</b> đường tròn: tiếp tuyến, tiếp điểm $H$','Đường thẳng <b>cắt</b> đường tròn tại 2 điểm, $AB=2\\sqrt{R^2-d^2}='+(k===2?f2(2*Math.sqrt(r*r-d*d)):'')+'$'][k]);}
};
MODELS.twocircles={
 setup:function(c){c.view(v(0,11,5));c.slider('R','R',1,3,.1,2.5);c.slider('r','r',.5,3,.1,1.5);c.slider('d','OO′',0,6.5,.1,3.2);
  c.hint('kéo $OO\'$ và so sánh với $R+r$, $R-r$: đủ năm vị trí tương đối của hai đường tròn.');},
 build:function(c,p){var R=Math.max(p.R,p.r),r=Math.min(p.R,p.r),d=p.d,O=P(-d/2,0),O2=P(d/2,0),e=.05,st;disk(c,O,p.R,C.a,.25);ring(c,O,p.R,C.a,.05);disk(c,O2,p.r,C.b,.25,.06);ring(c,O2,p.r,C.b,.05);if(d>.01)c.dash(O,O2,C.w);pt(c,O,'O',C.a,-.3,.4);pt(c,O2,"O'",C.b,.3,.4);
  if(d<.01&&R-r<.01)st='Hai đường tròn <b>trùng nhau</b>';else if(d>R+r+e)st='<b>Ngoài nhau</b>: $OO\'>R+r$, 0 điểm chung';else if(Math.abs(d-R-r)<=e)st='<b>Tiếp xúc ngoài</b>: $OO\'=R+r$, 1 điểm chung';else if(d>R-r+e)st='<b>Cắt nhau</b>: $R-r&lt;OO\'&lt;R+r$, 2 điểm chung';else if(Math.abs(d-(R-r))<=e&&R-r>.01)st='<b>Tiếp xúc trong</b>: $OO\'=R-r$, 1 điểm chung';else st='<b>Đựng nhau</b>: $OO\'&lt;R-r$'+(d<.01?' (đồng tâm)':'')+', 0 điểm chung';
  if(d>.01){var x=(d*d+p.R*p.R-p.r*p.r)/(2*d),h2=p.R*p.R-x*x;if(h2>.02){var h=Math.sqrt(h2);pt(c,P(-d/2+x,-h),'A',C.e,0,-.45);pt(c,P(-d/2+x,h),'B',C.e,0,.5);c.dash(P(-d/2+x,-h),P(-d/2+x,h),C.e);}else if(h2>-.3&&/Tiếp/.test(st))pt(c,P(-d/2+(x>0?p.R:-p.R),0),'A',C.e,0,-.5);}
  c.info('$OO\'='+f1(d)+'$, $R+r='+f1(R+r)+'$, $R-r='+f1(R-r)+'$ ($R\\ge r$)<br>'+st);}
};
/* ===== Chương VI ===== */
MODELS.parabola={
 setup:function(c){c.view(v(0,13,.01));c.slider('a','a',-3,3,.25,.5);c.slider('x','x',-4,4,.25,2);
  c.hint('đổi dấu $a$: parabol quay bề lõm lên hoặc xuống. $|a|$ càng lớn thì parabol càng hẹp. Hai điểm $x$ và $-x$ luôn đối xứng qua $Oy$.');},
 build:function(c,p){axes(c);if(p.a)plot(c,function(x){var y=p.a*x*x;return Math.abs(y)>5?NaN:y;},-6,6,C.a);var y=p.a*p.x*p.x;if(p.a&&Math.abs(y)<=5){c.ball(P(p.x,-y),C.e,.15);c.ball(P(-p.x,-y),C.b,.15);c.dash(P(p.x,-y),P(-p.x,-y),C.e);}
  c.ball(P(0,0),C.red,.12);
  c.info(p.a?'$y='+sgn(p.a,'x^2',true)+'$; tại $x=\\pm'+f2(Math.abs(p.x))+'$: $y='+f2(y)+'$<br>'+(p.a>0?'$a>0$: nằm phía trên trục hoành, $O$ là điểm thấp nhất':'$a<0$: nằm phía dưới trục hoành, $O$ là điểm cao nhất'):'$a=0$: không phải hàm số $y=ax^2$ ($a\\ne0$)');}
};
MODELS.quadratic={
 setup:function(c){c.view(v(0,13,.01));c.slider('a','a',-2,2,.5,1);c.slider('b','b',-4,4,1,-2);c.slider('cc','c',-4,4,1,-3);
  c.hint('nghiệm của $ax^2+bx+c=0$ là hoành độ giao điểm của đồ thị với trục hoành. Theo dõi dấu của $\\Delta=b^2-4ac$ khi số giao điểm thay đổi.');},
 build:function(c,p){axes(c);if(!p.a){c.info('$a=0$: không phải phương trình bậc hai.');return;}plot(c,function(x){var y=p.a*x*x+p.b*x+p.cc;return Math.abs(y)>5?NaN:y;},-6,6,C.a);
  var D=p.b*p.b-4*p.a*p.cc,t='$'+ax2(p.a,p.b,p.cc)+'=0$ &nbsp; $\\Delta='+f2(D)+'$<br>';if(D<-1e-9)t+='$\\Delta<0$: <b>vô nghiệm</b>';else{var s=Math.sqrt(Math.max(0,D)),x1=(-p.b+s)/(2*p.a),x2=(-p.b-s)/(2*p.a);[x1,x2].forEach(function(x){if(Math.abs(x)<=6)c.ball(P(x,0),C.e,.17);});t+=D<1e-9?'$\\Delta=0$: nghiệm kép $x_1=x_2='+f2(x1)+'$':'$\\Delta>0$: hai nghiệm $x_1='+f2(x1)+'$, $x_2='+f2(x2)+'$';}
  c.info(t);}
};
MODELS.viete={
 setup:function(c){c.view(v(0,9,7));c.slider('S','Tổng S',2,10,.5,7);c.slider('u','Chiều rộng u',0,10,.1,2);c.slider('P','Tích cần đạt P',1,25,1,12);
  c.hint('hình chữ nhật có hai cạnh $u$ và $S-u$. Kéo $u$ để diện tích đúng bằng $P$: khi đó $u$ là nghiệm của $x^2-Sx+P=0$.');},
 build:function(c,p){var u=Math.min(p.u,p.S),w=p.S-u,area=u*w,ok=Math.abs(area-p.P)<.16,k=.62;c.box(Math.max(.03,w*k),.25,Math.max(.03,u*k),ok?C.c:C.a,v(0,.13,0),{transparent:true,opacity:.85});c.label('S − u = '+f1(w),v(0,.5,u*k/2+.5));c.label('u = '+f1(u),v(-w*k/2-1.1,.5,0));c.label(f2(area),v(0,.7,0),'#f6d55c');
  var D=p.S*p.S-4*p.P,s=Math.sqrt(Math.max(0,D));
  c.info('$u+v='+f1(p.S)+'$, $uv='+f2(area)+'$ (cần $'+p.P+'$) '+(ok?'<b>✓</b>':'')+'<br>$x^2-'+f1(p.S)+'x+'+p.P+'=0$: $\\Delta='+f2(D)+'$ '+(D<0?'— không có hai số nào như vậy':'— $x='+f2((p.S+s)/2)+'$ và $x='+f2((p.S-s)/2)+'$'));}
};
MODELS.garden={
 setup:function(c){c.view(v(0,9,8));c.slider('d','Dài hơn rộng (m)',0,10,1,4);c.slider('x','Chiều rộng x (m)',1,16,.5,6);c.slider('S','Diện tích cần (m²)',20,240,5,140);
  c.hint('mảnh vườn dài hơn rộng $d$ mét. Tìm $x$ để diện tích đúng yêu cầu: đó là nghiệm dương của $x(x+d)=S$.');},
 build:function(c,p){var L=p.x+p.d,k=9/26,s=p.x*L,ok=Math.abs(s-p.S)<.01;c.box(L*k,.15,p.x*k,ok?C.c:0x3f8f4f,v(0,.08,0));var a=L*k/2,b=p.x*k/2;for(var i=0;i<=8;i++){[[-a+2*a*i/8,-b],[-a+2*a*i/8,b]].forEach(function(q){c.box(.07,.45,.07,0xc58b4e,v(q[0],.3,q[1]));});}[[-b],[b]].forEach(function(z){c.box(2*a,.06,.05,0xc58b4e,v(0,.42,z[0]));});[-a,a].forEach(function(x){c.box(.05,.06,2*b,0xc58b4e,v(x,.42,0));});
  c.label('x + '+p.d+' = '+f1(L)+' m',v(0,.6,b+.6));c.label('x = '+f1(p.x)+' m',v(-a-1.2,.6,0));
  var r=(-p.d+Math.sqrt(p.d*p.d+4*p.S))/2;c.info('$S=x(x+'+p.d+')='+f2(s)+'$ m² (cần $'+p.S+'$ m²) '+(ok?'<b>✓</b>':'')+'<br>$x^2+'+p.d+'x-'+p.S+'=0$ có nghiệm dương $x\\approx'+f2(r)+'$; nghiệm âm bị loại');}
};
/* ===== Chương VII ===== */
MODELS.freqbars={
 setup:function(c){c.view(v(0,7,10),v(0,1.5,0));c.params.line=0;[2,5,9,8,4,2].forEach(function(x,i){c.slider('v'+i,'Điểm '+(5+i),0,15,1,x);});c.button('Cột ↔ Đoạn thẳng',function(){c.params.line=1-c.params.line;c.rebuild();});
  c.hint('chỉnh số học sinh đạt mỗi điểm. Chiều cao cột chính là tần số; tổng các tần số bằng cỡ mẫu $N$.');},
 build:function(c,p){var N=0,s=0,mx=0,md=[],pr=null;for(var i=0;i<6;i++){var m=p['v'+i];N+=m;s+=m*(5+i);if(m>mx){mx=m;md=[5+i];}else if(m===mx&&m)md.push(5+i);var x=-4.5+i*1.8,h=m*.3;if(p.line){var q=v(x,h,0);c.ball(q,C.b,.16);if(pr)c.rod(pr,q,C.b,.05);pr=q;c.dash(v(x,0,0),q,C.g);}else if(h>0)c.box(1,h,1,[C.a,C.b,C.c,C.d,C.f,C.e][i],v(x,h/2,0));c.label(String(5+i),v(x,.1,1.1));c.label(String(m),v(x,h+.45,0),'#f6d55c');}
  c.rod(v(-5.6,0,0),v(5.6,0,0),C.g,.03);c.info('Cỡ mẫu $N='+N+'$; điểm trung bình $\\approx'+(N?f2(s/N):'—')+'$<br>Giá trị có tần số lớn nhất: $'+(md.join(';\\ ')||'—')+'$ (tần số $'+mx+'$)');}
};
MODELS.relfreq={
 setup:function(c){c.view(v(0,8,10),v(0,1,0));c.params.pie=1;var n=['Đi bộ','Xe đạp','Xe buýt','Xe máy'];[8,14,10,8].forEach(function(x,i){c.slider('v'+i,n[i],0,30,1,x);});c.button('Quạt ↔ Cột',function(){c.params.pie=1-c.params.pie;c.rebuild();});
  c.hint('tần số tương đối $f=\\frac mN\\cdot100\\%$. Nhân đôi tất cả tần số thì tần số tương đối và hình quạt không đổi.');},
 build:function(c,p){var n=['Đi bộ','Xe đạp','Xe buýt','Xe máy'],cols=[C.a,C.b,C.c,C.d],V=[p.v0,p.v1,p.v2,p.v3],N=V.reduce(function(a,b){return a+b;},0),a0=0,t='';V.forEach(function(m,i){var f=N?m/N:0;if(p.pie){if(f>0){wedge(c,P(0,0),0,3,a0,a0+f*2*PI-.02,cols[i],.5,.95);c.label(n[i]+' '+f1(f*100)+'%',pol(3.7,a0+f*PI,.7),'#fff',.42);a0+=f*2*PI;}}else{var h=f*7;if(h>0)c.box(1.2,h,1.2,cols[i],v(-3.6+i*2.4,h/2,0));c.label(n[i],v(-3.6+i*2.4,.1,1.3),'#fff',.4);c.label(f1(f*100)+'%',v(-3.6+i*2.4,h+.45,0),'#f6d55c');}t+=n[i]+' $\\frac{'+m+'}{'+(N||1)+'}$ &nbsp;';});
  c.info('$N='+N+'$: '+t+'<br>Góc ở tâm hình quạt $=f\\cdot360^\\circ$: '+V.map(function(m){return '$'+Math.round(N?m/N*360:0)+'^\\circ$';}).join(', '));}
};
var HT=[148,150,151,152,152,153,154,154,155,155,156,156,157,157,157,158,158,158,159,159,160,160,160,161,161,162,162,163,163,164,165,165,166,167,168,169,170,171,173,175];
MODELS.histo={
 setup:function(c){c.view(v(0,7,10),v(0,1.5,0));c.params.pl=0;c.slider('w','Độ dài nhóm (cm)',2,10,1,5);c.button('Cột ↔ Đoạn thẳng',function(){c.params.pl=1-c.params.pl;c.rebuild();});
  c.hint('cùng $40$ số đo chiều cao, đổi độ dài nhóm thì biểu đồ đổi dáng. Nhóm quá nhỏ hoặc quá lớn đều khó nhìn ra đặc điểm.');},
 build:function(c,p){var a=145,n=Math.ceil((176-a)/p.w),pr=null,mx=0,mi=0,W=10/n;for(var i=0;i<n;i++){var lo=a+i*p.w,hi=lo+p.w,m=HT.filter(function(x){return x>=lo&&x<hi;}).length,h=m/40*9,x=-5+W*(i+.5);if(m>mx){mx=m;mi=lo;}
   if(p.pl){var q=v(x,h,0);c.ball(q,C.b,.14);if(pr)c.rod(pr,q,C.b,.05);pr=q;}else if(h>0)c.box(W*.98,h,.9,C.a,v(x,h/2,0));c.label(f1(m/40*100)+'%',v(x,h+.4,0),'#f6d55c',Math.min(.42,.13+W*.2));c.label(String(lo),v(x-W/2,.05,.9),'#cdd6ea',.3);}
  c.label(String(a+n*p.w),v(5,.05,.9),'#cdd6ea',.3);c.rod(v(-5.3,0,0),v(5.3,0,0),C.g,.03);
  c.info('$N=40$ học sinh, chia thành $'+n+'$ nhóm $[a;b)$ dài $'+p.w+'$ cm<br>Nhóm nhiều nhất: $['+mi+';'+(mi+p.w)+')$ với tần số $'+mx+'$, tần số tương đối $'+f1(mx/40*100)+'\\%$');}
};
/* ===== Chương VIII ===== */
var EV2=[{n:'tổng số chấm bằng 7',f:function(i,j){return i+j===7;}},{n:'hai mặt giống nhau',f:function(i,j){return i===j;}},{n:'tổng số chấm lớn hơn 9',f:function(i,j){return i+j>9;}},{n:'có ít nhất một mặt 6 chấm',f:function(i,j){return i===6||j===6;}},{n:'tích số chấm là số lẻ',f:function(i,j){return i*j%2===1;}}];
MODELS.twodice={
 setup:function(c){c.view(v(0,10,8));c.ev=0;c.last=null;c.cnt=0;c.fav=0;c.button('Đổi biến cố',function(){c.ev=(c.ev+1)%EV2.length;c.cnt=c.fav=0;c.rebuild();});
  function roll(n){for(var k=0;k<n;k++){var i=1+Math.floor(Math.random()*6),j=1+Math.floor(Math.random()*6);c.last=[i,j];c.cnt++;if(EV2[c.ev].f(i,j))c.fav++;}c.rebuild();}
  c.button('🎲 Gieo 1 lần',function(){roll(1);});c.button('Gieo 100 lần',function(){roll(100);});
  c.hint('không gian mẫu có $6\\cdot6=36$ ô đồng khả năng. Đếm số ô cam (kết quả thuận lợi) rồi chia cho $36$.');},
 reset:function(c){c.cnt=c.fav=0;c.last=null;},
 build:function(c){var E=EV2[c.ev],k=0;for(var i=1;i<=6;i++){c.label(String(i),v(-4.1,.3,-3.5+i),'#8db7ff');c.label(String(i),v(-3.5+i,.3,-3.6),'#a8f0c2');for(var j=1;j<=6;j++){var on=E.f(i,j),la=c.last&&c.last[0]===i&&c.last[1]===j;if(on)k++;c.box(.88,la?1:on?.45:.15,.88,la?C.e:on?C.b:C.a,v(-3.5+j,(la?1:on?.45:.15)/2,-3.5+i),{transparent:!on&&!la,opacity:on||la?1:.65});}}
  c.info('Biến cố: '+E.n+'. $n(\\Omega)=36$, $n(E)='+k+'$, $P(E)=\\frac{'+k+'}{36}\\approx'+f2(k/36)+'$<br>'+(c.cnt?'Đã gieo $'+c.cnt+'$ lần'+(c.last?', lần cuối $('+c.last.join(';')+')$':'')+': tần suất $'+f2(c.fav/c.cnt)+'$':'Bấm nút gieo để kiểm nghiệm'));}
};
MODELS.urn={
 setup:function(c){c.view(v(0,7,9),v(0,1,0));c.slider('d','Bi đỏ',0,8,1,3);c.slider('x','Bi xanh',0,8,1,2);c.slider('t','Bi trắng',0,8,1,4);c.n=0;c.k=0;c.last='';
  function draw(m){var p=c.params,N=p.d+p.x+p.t;if(!N)return;for(var i=0;i<m;i++){var r=Math.random()*N;c.last=r<p.d?'đỏ':r<p.d+p.x?'xanh':'trắng';c.n++;if(c.last==='đỏ')c.k++;}c.rebuild();}
  c.button('Lấy 1 bi (có trả lại)',function(){draw(1);});c.button('Lấy 100 lần',function(){draw(100);});c.key='';
  c.hint('các viên bi cùng kích thước nên đồng khả năng được lấy. Xác suất lấy bi đỏ $=\\frac{\\text{số bi đỏ}}{\\text{tổng số bi}}$.');},
 reset:function(c){c.n=c.k=0;c.last='';},
 build:function(c,p){var key=[p.d,p.x,p.t].join();if(key!==c.key){c.key=key;c.n=c.k=0;c.last='';}var N=p.d+p.x+p.t,i=0;function put(m,col){for(var k=0;k<m;k++,i++){var r=i%9,l=Math.floor(i/9),R=r===0?0:1.15,t=(r-1)/8*2*PI+l*.4;var b=c.mesh(new T.SphereGeometry(.42,24,18),col,{roughness:.25});b.position.set(R*Math.cos(t),.45+l*.8,R*Math.sin(t));}}
  put(p.d,0xe74c3c);put(p.x,0x2f7de1);put(p.t,0xf4f4f4);var g=c.mesh(new T.CylinderGeometry(1.8,1.7,2.9,40,1,true),0x9fd3ff,{transparent:true,opacity:.18,side:T.DoubleSide});g.position.y=1.45;ring(c,P(0,0),1.8,0x9fd3ff,.04,2.9);
  if(c.last){var b2=c.mesh(new T.SphereGeometry(.5,24,18),{'đỏ':0xe74c3c,'xanh':0x2f7de1,'trắng':0xf4f4f4}[c.last]);b2.position.set(3.4,.5,0);c.label('vừa lấy',v(3.4,1.4,0),'#fff',.4);}
  c.info(N?'$P(\\text{đỏ})=\\frac{'+p.d+'}{'+N+'}\\approx'+f2(p.d/N)+'$, $P(\\text{xanh})=\\frac{'+p.x+'}{'+N+'}$, $P(\\text{trắng})=\\frac{'+p.t+'}{'+N+'}$<br>'+(c.n?'Đã lấy $'+c.n+'$ lần, bi đỏ $'+c.k+'$ lần: tần suất $'+f2(c.k/c.n)+'$':'Bấm nút để lấy bi'):'Hộp đang rỗng: hãy thêm bi.');}
};
/* ===== Chương IX ===== */
MODELS.inscribed={
 setup:function(c){c.view(v(0,11,5));c.slider('g','Cung AB (độ)',20,300,2,110);c.slider('m','Vị trí M (%)',5,95,1,40);
  c.hint('kéo $M$ chạy trên cung còn lại: góc nội tiếp $\\widehat{AMB}$ không đổi và luôn bằng nửa số đo cung bị chắn. Khi cung là $180^\\circ$, góc bằng $90^\\circ$.');},
 build:function(c,p){var R=3.4,O=P(0,0),g=p.g*RAD,t0=-PI/2-g/2,t1=-PI/2+g/2,A=pol(R,t0),B=pol(R,t1),tm=t1+(2*PI-g)*p.m/100,M=pol(R,tm);disk(c,O,R,C.a,.15);ring(c,O,R,C.g,.04);arc(c,O,R,t0,t1,C.b,.1);
  c.rod(M,A,C.c,.05);c.rod(M,B,C.c,.05);c.rod(O,A,C.w,.035);c.rod(O,B,C.w,.035);pt(c,O,'O',C.red,0,-.5);pt(c,A,'A',C.e,-.4,.3);pt(c,B,'B',C.e,.4,.3);pt(c,M,'M',C.c,0,-.5);wedge(c,O,0,.6,t0,t1,C.e,.08);
  c.info('sđ cung $AB$ bị chắn $='+p.g+'^\\circ$ (góc ở tâm)<br>$\\widehat{AMB}='+f1(deg(angAt(M,A,B)))+'^\\circ=\\frac12\\cdot'+p.g+'^\\circ$ ✓'+(p.g===180?' — góc nội tiếp chắn nửa đường tròn':''));}
};
function circum(A,B,C_){var d=2*(A.x*(B.z-C_.z)+B.x*(C_.z-A.z)+C_.x*(A.z-B.z));if(Math.abs(d)<1e-6)return null;function s(q){return q.x*q.x+q.z*q.z;}return P((s(A)*(B.z-C_.z)+s(B)*(C_.z-A.z)+s(C_)*(A.z-B.z))/d,(s(A)*(C_.x-B.x)+s(B)*(A.x-C_.x)+s(C_)*(B.x-A.x))/d);}
MODELS.circumin={
 setup:function(c){c.view(v(0,12,5));c.pts=[P(-.6,-2.6),P(-3,1.6),P(3,1.6)];c.draggable(c.pts);c.params.m=0;c.button('Ngoại tiếp ↔ Nội tiếp ↔ Cả hai',function(){c.params.m=(c.params.m+1)%3;c.rebuild();});
  c.hint('kéo các đỉnh. Tâm đường tròn ngoại tiếp là giao ba đường trung trực (nằm ngoài khi tam giác tù); tâm đường tròn nội tiếp là giao ba đường phân giác (luôn nằm trong).');},
 reset:function(c){c.pts.splice(0,3,P(-.6,-2.6),P(-3,1.6),P(3,1.6));},
 build:function(c,p){var A=c.pts[0],B=c.pts[1],C_=c.pts[2],a=dist(B,C_),b=dist(A,C_),e=dist(A,B),s=(a+b+e)/2,S=Math.sqrt(Math.max(0,s*(s-a)*(s-b)*(s-e))),O=circum(A,B,C_);drawPoly(c,[A,B,C_],'ABC',C.a);if(S<.15||!O){c.info('Ba điểm gần thẳng hàng: kéo lại các đỉnh nhé.');return;}
  var R=a*b*e/(4*S),r=S/s,I=A.clone().multiplyScalar(a).add(B.clone().multiplyScalar(b)).add(C_.clone().multiplyScalar(e)).multiplyScalar(1/(a+b+e));
  if(p.m!==1&&R<9){ring(c,O,R,C.b,.05);pt(c,O,'O',C.b);[[A,B],[B,C_],[C_,A]].forEach(function(q){c.dash(lerp(q[0],q[1],.5),O,C.b);});}
  if(p.m!==0){disk(c,I,r,C.c,.3,.08);ring(c,I,r,C.c,.05);pt(c,I,'I',C.c);[A,B,C_].forEach(function(q){c.dash(q,I,C.c);});}
  c.info((p.m!==1?'Ngoại tiếp: $R=OA=OB=OC='+f2(R)+'$<br>':'')+(p.m!==0?'Nội tiếp: $r='+f2(r)+'$ (cách đều ba cạnh)':'$BC='+f2(a)+'$, $CA='+f2(b)+'$, $AB='+f2(e)+'$'));}
};
MODELS.cyclic={
 setup:function(c){c.view(v(0,11,5));c.slider('a','A',95,175,1,130);c.slider('b','B',185,265,1,205);c.slider('cc','C',275,355,1,330);c.slider('d','D',5,85,1,50);c.slider('k','Kéo D rời đường tròn',.5,1.4,.02,1);
  c.hint('khi cả bốn đỉnh nằm trên đường tròn, tổng hai góc đối luôn bằng $180^\\circ$. Kéo $D$ rời đường tròn: tổng không còn bằng $180^\\circ$.');},
 build:function(c,p){var R=3.2,O=P(0,0),q=[pol(R,p.a*RAD),pol(R,p.b*RAD),pol(R,p.cc*RAD),pol(R*p.k,p.d*RAD)];ring(c,O,R,C.b,.05);drawPoly(c,q,'ABCD',Math.abs(p.k-1)<.005?C.c:C.a);pt(c,O,'O',C.red);
  var g=[0,1,2,3].map(function(i){return deg(angAt(q[i],q[(i+3)%4],q[(i+1)%4]));}),ok=Math.abs(p.k-1)<.005;
  c.info('$\\hat A+\\hat C='+f1(g[0])+'^\\circ+'+f1(g[2])+'^\\circ='+f1(g[0]+g[2])+'^\\circ$<br>$\\hat B+\\hat D='+f1(g[1])+'^\\circ+'+f1(g[3])+'^\\circ='+f1(g[1]+g[3])+'^\\circ$ '+(ok?'— <b>tứ giác nội tiếp ✓</b>':'— không nội tiếp'));}
};
MODELS.regular={
 setup:function(c){c.view(v(0,10,6));c.slider('n','Số cạnh n',3,12,1,6);c.slider('q','Quay (độ)',0,360,1,0);
  c.hint('quay đa giác quanh tâm $O$: cứ sau mỗi góc $\\frac{360^\\circ}n$ hình lại trùng với chính nó (khung mờ).');},
 build:function(c,p){var R=3.2,n=p.n,q=[],q0=[];for(var i=0;i<n;i++){var t=PI/2+2*PI*i/n;q0.push(pol(R,t));q.push(pol(R,t-p.q*RAD));}for(i=0;i<n;i++)c.dash(q0[i],q0[(i+1)%n],C.g);ring(c,P(0,0),R,C.g,.025);c.poly(q,C.a,.25,0,{opacity:.8});for(i=0;i<n;i++)c.rod(q[i].clone().setY(.25),q[(i+1)%n].clone().setY(.25),C.w,.04);
  c.ball(q[0].clone().setY(.25),C.red,.18);c.label('A',q[0].clone().multiplyScalar(1.15).setY(.6));c.ball(v(0,.3,0),C.e,.12);c.label('O',v(.3,.7,0));var u=360/n,ok=Math.abs(p.q/u-Math.round(p.q/u))<.012;
  c.info('Đa giác đều $'+n+'$ cạnh: mỗi góc $=\\frac{(n-2)180^\\circ}n='+f2((n-2)*180/n)+'^\\circ$<br>Quay thuận chiều $'+p.q+'^\\circ$ '+(ok?'— <b>trùng với chính nó ✓</b>':'— chưa trùng')+' (bội của $'+f2(u)+'^\\circ$)');}
};
/* ===== Chương X ===== */
MODELS.cylcone={
 setup:function(c){c.view(v(5,5,8),v(0,1.6,0));c.params.m=0;c.slider('r','Bán kính r',.5,2.5,.1,1.5);c.slider('h','Chiều cao h',1,4,.1,3);c.slider('u','Tạo hình (quay)',5,360,5,360);c.button('Hình trụ ↔ Hình nón',function(){c.params.m=1-c.params.m;c.rebuild();});
  c.hint('kéo "Tạo hình": quay hình chữ nhật quanh một cạnh được hình trụ; quay tam giác vuông quanh một cạnh góc vuông được hình nón.');},
 build:function(c,p){var r=p.r,h=p.h,g=p.m?new T.ConeGeometry(r,h,64,1,p.u<360,0,p.u*RAD):new T.CylinderGeometry(r,r,h,64,1,p.u<360,0,p.u*RAD);var m=c.mesh(g,p.m?C.b:C.a,{transparent:true,opacity:.6,side:T.DoubleSide});m.position.y=h/2;ring(c,P(0,0),r,C.w,.025);if(!p.m)ring(c,P(0,0),r,C.w,.025,h);
  c.dash(v(0,0,0),v(0,h,0),C.e);var a=p.u*RAD,e=v(r*Math.sin(a),0,r*Math.cos(a));c.rod(v(0,.01,0),e,C.red,.035);c.rod(e,p.m?v(0,h,0):e.clone().setY(h),C.c,.045);if(!p.m)c.rod(v(0,h,0),e.clone().setY(h),C.red,.035);c.label('h',v(.25,h*.5,0),'#f6d55c',.45);c.label('r',e.clone().multiplyScalar(.5).setY(-.1),'#ff9a9a',.45);
  var l=Math.sqrt(r*r+h*h);c.info(p.m?'Hình nón: $l=\\sqrt{r^2+h^2}='+f2(l)+'$, $S_{xq}=\\pi rl\\approx'+f2(PI*r*l)+'$<br>$V=\\frac13\\pi r^2h\\approx'+f2(PI*r*r*h/3)+'$ (bằng $\\frac13$ hình trụ cùng đáy, cùng chiều cao)':'Hình trụ: $S_{xq}=2\\pi rh\\approx'+f2(2*PI*r*h)+'$, $S_{tp}=2\\pi r(r+h)\\approx'+f2(2*PI*r*(r+h))+'$<br>$V=\\pi r^2h\\approx'+f2(PI*r*r*h)+'$');}
};
MODELS.sphere={
 setup:function(c){c.view(v(5,5,8),v(0,2,0));c.slider('r','Bán kính R',1,2.5,.1,2);c.slider('d','Mặt phẳng cắt',-1,1,.05,.4);
  c.hint('mặt phẳng cắt hình cầu theo một hình tròn; qua tâm thì được hình tròn lớn có bán kính bằng $R$.');},
 build:function(c,p){var R=p.r,d=p.d*R,s=Math.sqrt(Math.max(0,R*R-d*d)),O=v(0,R,0);var m=c.mesh(new T.SphereGeometry(R,48,32),C.a,{transparent:true,opacity:.45});m.position.copy(O);var pl=c.mesh(new T.BoxGeometry(5.4,.02,5.4),C.g,{transparent:true,opacity:.25});pl.position.y=R+d;
  if(s>.02){disk(c,v(0,R+d-.02,0),s,C.b,.8,.04);ring(c,v(0,R+d,0),s,C.e,.035);c.rod(v(0,R+d+.04,0),v(s,R+d+.04,0),C.red,.03);}c.ball(O,C.red,.08);c.dash(O,v(0,R+d,0),C.e);c.dash(O,v(s,R+d,0),C.w);
  c.info('$S=4\\pi R^2\\approx'+f2(4*PI*R*R)+'$, $V=\\frac43\\pi R^3\\approx'+f2(4/3*PI*R*R*R)+'$<br>Mặt cắt cách tâm $'+f2(Math.abs(d))+'$: hình tròn bán kính $\\sqrt{R^2-d^2}='+f2(s)+'$'+(Math.abs(d)<1e-9?' — <b>đường tròn lớn</b>':''));}
};
/* ===== Trải nghiệm ===== */
MODELS.mix={
 setup:function(c){c.view(v(0,5.5,12.5),v(0,2.6,0));c.slider('a','Nồng độ loại I (%)',0,30,1,5);c.slider('b','Nồng độ loại II (%)',0,60,1,20);c.slider('x','Loại I (g)',0,300,10,200);c.slider('y','Loại II (g)',0,300,10,100);
  c.hint('nồng độ sau khi trộn luôn nằm giữa hai nồng độ ban đầu. Tìm lượng mỗi loại để được đúng nồng độ cần pha.');},
 build:function(c,p){function cup(x,m,q,lab){var h=m/600*4,g=c.mesh(new T.CylinderGeometry(.95,.85,4.2,32,1,true),0xbfe3ff,{transparent:true,opacity:.18,side:T.DoubleSide});g.position.set(x,2.1,0);if(h>.01){var col=new T.Color(0xd8f0ff).lerp(new T.Color(0x1546c0),Math.min(1,q/45));var l=c.mesh(new T.CylinderGeometry(.86,.82,h,32),col,{transparent:true,opacity:.85});l.position.set(x,h/2+.02,0);}c.label(lab,v(x,4.7,0),'#fff',.45);c.label(f1(q)+'%',v(x,h+.4,.9),'#f6d55c',.42);}
  var M=p.x+p.y,s=p.a*p.x/100+p.b*p.y/100;cup(-3.4,p.x,p.a,'Loại I');cup(0,p.y,p.b,'Loại II');cup(3.6,M,M?s/M*100:0,'Hỗn hợp');
  c.info('Khối lượng: $x+y='+M+'$ g; chất tan: $'+f2(s)+'$ g<br>Nồng độ hỗn hợp $=\\frac{'+f2(s)+'}{'+(M||1)+'}\\cdot100\\%='+(M?f2(s/M*100):0)+'\\%$');}
};
MODELS.gene={
 setup:function(c){c.view(v(0,8,7));c.params.p1=1;c.params.p2=1;c.cnt=[0,0];var G=['AA','Aa','aa'];c.button('Đổi cây bố',function(){c.params.p1=(c.params.p1+1)%3;c.cnt=[0,0];c.rebuild();});c.button('Đổi cây mẹ',function(){c.params.p2=(c.params.p2+1)%3;c.cnt=[0,0];c.rebuild();});c.G=G;
  c.button('Lai 100 cây con',function(){for(var i=0;i<100;i++){var g=G[c.params.p1][Math.random()<.5?0:1]+G[c.params.p2][Math.random()<.5?0:1];c.cnt[g==='aa'?1:0]++;}c.rebuild();});
  c.hint('gene A (trội, hạt vàng) lấn át gene a (lặn, hạt xanh). Lai $Aa\\times Aa$: xác suất cây con hạt vàng là $\\frac34$.');},
 reset:function(c){c.cnt=[0,0];},
 build:function(c,p){var g1=c.G[p.p1],g2=c.G[p.p2],k=0;for(var i=0;i<2;i++){c.label(g1[i],v(-1.1+i*2.2,.5,-4),'#8db7ff',.7);c.label(g2[i],v(-3,.5,-1.1+i*2.2),'#ffcf9a',.7);for(var j=0;j<2;j++){var g=[g1[j],g2[i]].sort().join(''),dom=g!=='aa';if(dom)k++;c.box(2,.2,2,0x3b4352,v(-1.1+j*2.2,.1,-1.1+i*2.2));var s=c.mesh(new T.SphereGeometry(.55,24,18),dom?0xf2c230:0x3fa34d);s.position.set(-1.1+j*2.2,.75,-1.1+i*2.2);c.label(g,v(-1.1+j*2.2,.4,-.2+i*2.2),'#fff',.42);}}
  var N=c.cnt[0]+c.cnt[1];c.info('Bố $'+g1+'$ × mẹ $'+g2+'$: $4$ kết quả đồng khả năng, $'+k+'$ kết quả hạt vàng<br>$P(\\text{hạt vàng})=\\frac{'+k+'}4$'+(N?'; lai $'+N+'$ cây: $'+c.cnt[0]+'$ vàng, tần suất $'+f2(c.cnt[0]/N)+'$':''));}
};
window.T8M={mount:mount,makeCtx:makeCtx,models:MODELS,glOK:glOK};
})();
