/* Mô hình 3D tương tác cho Toán 8 — three.js (đóng gói sẵn trong vendor/three) */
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

/* ===== Chương I ===== */
MODELS.monomial={
 setup:function(c){c.view(v(5,6,8),v(0,1,0));c.slider('k','Hệ số',1,4,1,2);c.slider('x','x',0.5,2.5,0.1,1.5);c.slider('y','y',0.5,2.5,0.1,1);c.button('Đổi đơn thức',function(){c.params.t=(c.params.t+1)%3;c.rebuild();});c.params.t=0;
  c.hint('kéo thanh x, y: số khối (hệ số) giữ nguyên, chỉ kích thước thay đổi. Đơn thức đồng dạng là các khối cùng hình dạng.');},
 build:function(c,p){
  var x=p.x,y=p.y,k=p.k,t=p.t,dims=[[x,x,y],[x,y,y],[x,x,x]][t],nm=['x^2y','xy^2','x^3'][t];
  for(var i=0;i<k;i++)c.box(dims[0],dims[2],dims[1],[C.a,C.b,C.c,C.d][i],v((i-(k-1)/2)*(dims[0]+.4),dims[2]/2,0));
  var val=k*dims[0]*dims[1]*dims[2];
  c.info('Đơn thức $'+k+nm+'$ — hệ số $'+k+'$, phần biến $'+nm+'$, bậc $3$.<br>Mỗi khối là hộp $'+nm.replace('^2','^2')+'$ (thể tích); giá trị $='+f2(val).replace(',','{,}')+'$');}
};
MODELS.polyblocks={
 setup:function(c){c.view(v(0,10,6));c.slider('a','Số x²',-3,3,1,2);c.slider('b','Số x',-4,4,1,-3);c.slider('cc','Số 1',-5,5,1,1);c.slider('x','x',0.5,2.5,0.1,1.6);
  c.hint('cho số khối âm (đỏ) và dương cùng loại triệt tiêu nhau: đó là thu gọn đa thức. Chỉ khối cùng hình dạng (đồng dạng) mới cộng được.');},
 build:function(c,p){
  var x=p.x,z0=-2.5,cx=-5;
  function row(n,w,d,col,z){for(var i=0;i<Math.abs(n);i++){c.box(w,.15,d,n>0?col:C.red,v(cx+i*(w+.2)+w/2,.08,z+d/2));}}
  row(p.a,x,x,C.a,z0);row(p.b,x,.5,C.b,z0+x+.4);row(p.cc,.5,.5,C.c,z0+x+1.3);
  var val=p.a*x*x+p.b*x+p.cc;
  function term(n,s,first){if(!n)return '';var sg=n<0?'-':(first?'':'+');var a=Math.abs(n);return sg+(a===1&&s?'':a)+s;}
  var poly=(term(p.a,'x^2',true)+term(p.b,'x',!p.a)+term(p.cc,'',!p.a&&!p.b))||'0';
  c.info('Đa thức $'+poly+'$ — bậc $'+(p.a?2:p.b?1:0)+'$. Khối xanh: dương, đỏ: âm.<br>Tại $x='+f1(x).replace(',','{,}')+'$: giá trị $='+f2(val).replace(',','{,}')+'$');}
};
MODELS.areamult={
 setup:function(c){c.view(v(0,11,7));c.slider('x','x',1,4,.1,3);c.slider('a','a',.5,3,.1,1.5);c.slider('b','b',.5,3,.1,1);c.slider('s','Tách',0,1,.05,0);
  c.hint('kéo "Tách" để thấy hình chữ nhật $(x+a)(x+b)$ gồm 4 phần: $x^2$, $ax$, $bx$, $ab$.');},
 build:function(c,p){
  var x=p.x,a=p.a,b=p.b,g=p.s*.6,ox=-(x+a)/2,oz=-(x+b)/2;
  function r(w,d,X,Z,col,t){c.box(w,.2,d,col,v(ox+X+w/2,.1,oz+Z+d/2));c.label(t,v(ox+X+w/2,.5,oz+Z+d/2),'#fff',.4);}
  r(x,x,0,0,C.a,'x²');r(a,x,x+g,0,C.b,'ax');r(x,b,0,x+g,C.c,'bx');r(a,b,x+g,x+g,C.d,'ab');
  c.label('x + a',v(0,.3,oz-.6));c.label('x + b',v(ox-1,.3,0));
  c.info('$(x+a)(x+b)=x^2+ax+bx+ab=x^2+(a+b)x+ab$<br>Diện tích $='+f2((x+a)*(x+b)).replace(',','{,}')+'$');}
};
/* ===== Chương II ===== */
MODELS.square_sum={
 setup:function(c){c.view(v(0,10,7));c.params.m=0;c.slider('a','a',1,4,.1,3);c.slider('b','b',.5,2.5,.1,1.2);c.slider('s','Tách',0,1,.05,0);
  c.button('Đổi hằng đẳng thức',function(){c.params.m=(c.params.m+1)%2;c.rebuild();});
  c.hint('chế độ 1: tách hình vuông $(a+b)^2$ thành 4 mảnh; chế độ 2: cắt góc $b^2$ khỏi $a^2$, kéo "Tách" để ghép phần còn lại thành hình chữ nhật $(a-b)(a+b)$.');},
 build:function(c,p){
  var a=p.a,b=Math.min(p.b,p.a-.2),g=p.s;
  if(p.m===0){var o=-(a+b)/2,d=g*.6;
   function r(w,h,X,Z,col,t){c.box(w,.2,h,col,v(o+X+w/2,.1,o+Z+h/2));c.label(t,v(o+X+w/2,.5,o+Z+h/2));}
   r(a,a,0,0,C.a,'a²');r(b,a,a+d,0,C.b,'ab');r(a,b,0,a+d,C.b,'ab');r(b,b,a+d,a+d,C.c,'b²');
   c.info('$(a+b)^2=a^2+2ab+b^2$ &nbsp; Diện tích $='+f2((a+b)*(a+b)).replace(',','{,}')+'$');
  }else{var o2=-a/2;
   c.box(a-b,.2,a,C.a,v(o2+(a-b)/2,.1,o2+a/2)); c.label('(a−b)·a',v(o2+(a-b)/2,.5,o2+a/2));
   // mảnh b×(a−b) xoay & dời sang để ghép
   var px=o2+(a-b)+b/2+g*0, pz=o2+(a-b)/2;
   var tx=o2+(a-b)/2, tz=o2+a+b/2;
   var m=c.box(b,.2,a-b,C.b,v(px+(tx-px)*g,.1+.8*Math.sin(Math.PI*g),pz+(tz-pz)*g)); m.rotation.y=Math.PI/2*g;
   c.label('(a−b)·b',m.position.clone().setY(.6));
   if(g<.05){var gh=c.box(b,.05,b,C.red,v(o2+a-b/2,.03,o2+a-b/2),{transparent:true,opacity:.25});c.label('b² (cắt bỏ)',v(o2+a-b/2,.4,o2+a-b/2),'#ff9a9a',.35);}
   c.info('$a^2-b^2=(a-b)(a+b)$ — giá trị $='+f2(a*a-b*b).replace(',','{,}')+'$');}
 }
};
function cubeBlocks(c,p,minus){
 var a=p.a,b=p.b,e=p.s*1.2;
 var parts=[[0,0,0,a,a,a,C.a,'a³'],[a,0,0,b,a,a,C.b,'a²b'],[0,a,0,a,b,a,C.b,'a²b'],[0,0,a,a,a,b,C.b,'a²b'],[a,a,0,b,b,a,C.c,'ab²'],[a,0,a,b,a,b,C.c,'ab²'],[0,a,a,a,b,b,C.c,'ab²'],[a,a,a,b,b,b,C.d,'b³']];
 var o=-(a+b)/2;
 parts.forEach(function(q){var cx=q[0]+q[3]/2+o,cy=q[1]+q[4]/2,cz=q[2]+q[5]/2+o;var dir=v(cx,cy-(a+b)/2,cz).normalize().multiplyScalar(e);c.box(q[3],q[4],q[5],q[6],v(cx,cy+.01,cz).add(dir));});
}
MODELS.cube_sum={
 setup:function(c){c.view(v(7,7,9),v(0,2,0));c.slider('a','a',1,3,.1,2);c.slider('b','b',.4,2,.1,1);c.slider('s','Tách',0,1,.05,.4);
  c.hint('đếm các khối: 1 khối $a^3$ (xanh), 3 khối $a^2b$ (cam), 3 khối $ab^2$ (lục), 1 khối $b^3$ (tím).');},
 build:function(c,p){cubeBlocks(c,p);c.info('$(a+b)^3=a^3+3a^2b+3ab^2+b^3$ &nbsp; Thể tích $='+f2(Math.pow(p.a+p.b,3)).replace(',','{,}')+'$');}
};
MODELS.cube_diff={
 setup:function(c){c.view(v(7,7,9),v(0,1.5,0));c.slider('a','a',1.5,3.5,.1,3);c.slider('b','b',.5,2.5,.1,1.2);c.slider('s','Tách',0,1,.05,.3);
  c.hint('khối lập phương $a^3$ bị khoét góc $b^3$ (đỏ mờ); phần còn lại gồm 3 khối hộp có chung cạnh $a-b$.');},
 build:function(c,p){
  var a=p.a,b=Math.min(p.b,a-.2),e=p.s,o=-a/2;
  c.box(a-b,a,a,C.a,v(o+b+(a-b)/2+e,a/2,o+a/2));
  c.box(b,a-b,a,C.b,v(o+b/2,b+(a-b)/2+e,o+a/2));
  c.box(b,b,a-b,C.c,v(o+b/2-e*.3,b/2,o+b+(a-b)/2+e));
  c.box(b,b,b,C.red,v(o+b/2,b/2,o+b/2),{transparent:true,opacity:.2});
  c.info('$a^3-b^3=(a-b)a^2+(a-b)ab+(a-b)b^2=(a-b)(a^2+ab+b^2)$<br>Giá trị $='+f2(a*a*a-b*b*b).replace(',','{,}')+'$');}
};
MODELS.factor={
 setup:function(c){c.view(v(0,11,6));c.params.g=0;c.slider('p','p',1,4,1,2);c.slider('q','q',1,4,1,3);
  c.button('🧩 Sắp thành hình chữ nhật',function(){c.params.g=1-c.params.g;c.rebuild();});
  c.hint('các mảnh $x^2+(p+q)x+pq$ ghép vừa khít thành hình chữ nhật cạnh $(x+p)$ và $(x+q)$: đó là phân tích thành nhân tử.');},
 build:function(c,p){
  var X=2.4,u=.6,P_=p.p,Q=p.q,tiles=[],o=-3;
  tiles.push({w:X,d:X,col:C.a,r:[0,0]});
  for(var i=0;i<P_;i++)tiles.push({w:u,d:X,col:C.b,r:[X+i*u,0]});
  for(var j=0;j<Q;j++)tiles.push({w:X,d:u,col:C.b,r:[0,X+j*u]});
  for(i=0;i<P_;i++)for(j=0;j<Q;j++)tiles.push({w:u,d:u,col:C.c,r:[X+i*u,X+j*u]});
  tiles.forEach(function(t,k){var sx=-6+(k%8)*1.6+t.w/2,sz=-3+Math.floor(k/8)*2.8+t.d/2;var rx=o+t.r[0]+t.w/2,rz=o+t.r[1]+t.d/2;var g=p.g;c.box(t.w,.15,t.d,t.col,v(g?rx:sx,.08,g?rz:sz));});
  c.info('$x^2+'+(P_+Q)+'x+'+(P_*Q)+(p.g?'=(x+'+P_+')(x+'+Q+')$':'$ — bấm nút để ghép'));}
};
/* ===== Chương III ===== */
function quadInfo(c,pts){var n='ABCD',s=0,h='';for(var i=0;i<4;i++){var a=deg(angAt(pts[i],pts[(i+3)%4],pts[(i+1)%4]));s+=a;h+='$\\hat '+n[i]+'='+Math.round(a)+'^\\circ$ ';}return h+'<br>Tổng $='+Math.round(s)+'^\\circ$';}
MODELS.quad={
 setup:function(c){c.view(v(0,11,5));c.pts=[P(-3,-2),P(3,-2.5),P(3.5,2),P(-2.5,2.2)];c.draggable(c.pts);
  c.hint('kéo các đỉnh vàng. Khi tứ giác còn lồi, tổng bốn góc luôn bằng $360^\\circ$; đường chéo $AC$ chia nó thành hai tam giác.');},
 reset:function(c){c.pts.splice(0,4,P(-3,-2),P(3,-2.5),P(3.5,2),P(-2.5,2.2));},
 build:function(c){var p=c.pts;drawPoly(c,p,'ABCD');c.dash(p[0],p[2],C.e);c.dash(p[1],p[3],C.f);
  c.info(convex(p)?quadInfo(c,p)+' — tứ giác lồi':'Tứ giác không lồi: kéo lại các đỉnh nhé.');}
};
MODELS.trapezoid={
 setup:function(c){c.view(v(0,11,5));c.slider('b1','Đáy lớn',3,8,.1,7);c.slider('b2','Đáy nhỏ',1,6,.1,3);c.slider('h','Cao',1,4,.1,3);c.slider('k','Lệch',-2,2,.1,0);
  c.hint('khi "Lệch" $=0$ ta được hình thang cân: hai cạnh bên bằng nhau, hai đường chéo bằng nhau, hai góc kề đáy bằng nhau.');},
 build:function(c,p){var A=P(-p.b2/2+p.k,-p.h/2),B=P(p.b2/2+p.k,-p.h/2),C_=P(p.b1/2,p.h/2),D_=P(-p.b1/2,p.h/2),pts=[A,B,C_,D_];
  drawPoly(c,pts,'ABCD',C.b);c.dash(A,C_,C.e);c.dash(B,D_,C.f);
  var ad=dist(A,D_),bc=dist(B,C_),ac=dist(A,C_),bd=dist(B,D_);
  c.info('$AB\\parallel CD$ &nbsp; $AD='+f2(ad)+'$, $BC='+f2(bc)+'$ '+mark(Math.abs(ad-bc)<.01)+' &nbsp; $AC='+f2(ac)+'$, $BD='+f2(bd)+'$ '+mark(Math.abs(ac-bd)<.01)+'<br>$\\hat C='+Math.round(deg(angAt(C_,B,D_)))+'^\\circ$, $\\hat D='+Math.round(deg(angAt(D_,A,C_)))+'^\\circ$ — '+(Math.abs(p.k)<.05?'<b>hình thang cân</b>':'hình thang thường'));}
};
MODELS.parallelogram={
 setup:function(c){c.view(v(0,11,5));c.pts=[P(-3,1.5),P(2,1.5),P(-1.5,-2)];c.draggable(c.pts);
  c.hint('kéo $A$, $B$, $D$ ($C$ tự dựng sao cho $ABCD$ là hình bình hành). Quan sát: $OA=OC$, $OB=OD$ luôn đúng.');},
 reset:function(c){c.pts.splice(0,3,P(-3,1.5),P(2,1.5),P(-1.5,-2));},
 build:function(c){var A=c.pts[0],B=c.pts[1],D_=c.pts[2],C_=B.clone().add(D_).sub(A),O=lerp(A,C_,.5),pts=[A,B,C_,D_];
  drawPoly(c,pts,'ABCD',C.c);c.dash(A,C_,C.e);c.dash(B,D_,C.f);c.ball(O,C.red,.12);c.label('O',O.clone().setY(.4));
  c.info('$AB='+f2(dist(A,B))+'=CD$, $AD='+f2(dist(A,D_))+'=BC$<br>$OA='+f2(dist(O,A))+'=OC$, $OB='+f2(dist(O,B))+'=OD$ &nbsp; $\\hat A=\\hat C='+Math.round(deg(angAt(A,B,D_)))+'^\\circ$');}
};
MODELS.rectangle={
 setup:function(c){c.view(v(0,11,5));c.slider('w','Dài',2,7,.1,5);c.slider('h','Rộng',1,4,.1,3);c.slider('g','Góc A',40,140,1,70);
  c.hint('kéo "Góc A" về $90^\\circ$: hình bình hành trở thành hình chữ nhật và hai đường chéo trở nên bằng nhau.');},
 build:function(c,p){var t=p.g*Math.PI/180,A=P(-p.w/2-Math.cos(t)*p.h/2,Math.sin(t)*p.h/2),B=A.clone().add(P(p.w,0)),D_=A.clone().add(P(Math.cos(t)*p.h,-Math.sin(t)*p.h)),C_=B.clone().add(D_).sub(A);
  drawPoly(c,[A,B,C_,D_],'ABCD',C.a);c.dash(A,C_,C.e);c.dash(B,D_,C.f);var ac=dist(A,C_),bd=dist(B,D_),O=lerp(A,C_,.5);c.ball(O,C.red,.1);
  c.info('$\\hat A='+p.g+'^\\circ$ &nbsp; $AC='+f2(ac)+'$, $BD='+f2(bd)+'$ '+mark(Math.abs(ac-bd)<.01)+'<br>'+(p.g===90?'<b>Hình chữ nhật</b>: $AC=BD$, trung tuyến $OA=\\frac{AC}{2}$':'Hình bình hành'));}
};
MODELS.rhombus={
 setup:function(c){c.view(v(0,11,5));c.slider('a','Cạnh',1.5,4,.1,3);c.slider('g','Góc A',30,150,1,60);
  c.hint('mọi góc: hai đường chéo luôn vuông góc. Kéo góc về $90^\\circ$: hình thoi thành hình vuông, hai đường chéo bằng nhau.');},
 build:function(c,p){var t=p.g*Math.PI/180/2,d1=2*p.a*Math.cos(t),d2=2*p.a*Math.sin(t),A=P(-d1/2,0),C_=P(d1/2,0),B=P(0,-d2/2),D_=P(0,d2/2);
  drawPoly(c,[A,B,C_,D_],'ABCD',C.d);c.dash(A,C_,C.e);c.dash(B,D_,C.f);c.box(.25,.02,.25,C.red,v(.125,.05,-.125));
  c.info('$AC='+f2(d1)+'$, $BD='+f2(d2)+'$, $AC\\perp BD$ ✓<br>$S=\\frac{AC\\cdot BD}{2}='+f2(d1*d2/2)+'$ — '+(p.g===90?'<b>hình vuông</b>':'hình thoi'));}
};
/* ===== Chương IV ===== */
function tri(c){c.pts=[P(-.5,-3),P(-4,2.5),P(4,2.5)];}
MODELS.thales={
 setup:function(c){c.view(v(0,11,4));tri(c);c.draggable(c.pts);c.slider('t','Vị trí DE',.1,.9,.01,.4);
  c.hint('kéo các đỉnh hoặc thanh "Vị trí DE": $DE\\parallel BC$ nên ba tỉ số luôn bằng nhau.');},
 reset:tri,
 build:function(c,p){var A=c.pts[0],B=c.pts[1],C_=c.pts[2],D_=lerp(A,B,p.t),E=lerp(A,C_,p.t);
  drawPoly(c,[A,B,C_],'ABC',C.a);c.rod(D_,E,C.b,.06);c.ball(D_,C.b,.12);c.ball(E,C.b,.12);c.label('D',D_.clone().add(P(-.4,0)).setY(.3));c.label('E',E.clone().add(P(.4,0)).setY(.3));
  c.poly([A,D_,E],C.b,.06,.02);
  c.info('$\\frac{AD}{AB}='+f2(dist(A,D_)/dist(A,B))+'$, $\\frac{AE}{AC}='+f2(dist(A,E)/dist(A,C_))+'$, $\\frac{DE}{BC}='+f2(dist(D_,E)/dist(B,C_))+'$<br>$\\frac{AD}{DB}='+f2(dist(A,D_)/dist(D_,B))+'=\\frac{AE}{EC}$');}
};
MODELS.midline={
 setup:function(c){c.view(v(0,11,4));tri(c);c.draggable(c.pts);c.hint('kéo các đỉnh: $MN$ luôn song song $BC$ và bằng nửa $BC$; ba đường trung bình chia tam giác thành 4 tam giác bằng nhau.');},
 reset:tri,
 build:function(c){var A=c.pts[0],B=c.pts[1],C_=c.pts[2],M=lerp(A,B,.5),N=lerp(A,C_,.5),K=lerp(B,C_,.5);
  drawPoly(c,[A,B,C_],'ABC',C.a);[[M,N],[N,K],[K,M]].forEach(function(s,i){c.rod(s[0],s[1],[C.b,C.c,C.d][i],.06);});
  [[M,'M'],[N,'N'],[K,'K']].forEach(function(q){c.ball(q[0],C.b,.12);c.label(q[1],q[0].clone().setY(.4).add(P(0,.3)));});
  c.poly([M,N,K],C.b,.06,.02);
  c.info('$MN='+f2(dist(M,N))+'$, $\\frac{BC}{2}='+f2(dist(B,C_)/2)+'$ ✓ &nbsp; $MN\\parallel BC$');}
};
MODELS.bisector={
 setup:function(c){c.view(v(0,11,4));tri(c);c.draggable(c.pts);c.hint('kéo các đỉnh: tỉ số $\\frac{DB}{DC}$ luôn bằng $\\frac{AB}{AC}$.');},
 reset:tri,
 build:function(c){var A=c.pts[0],B=c.pts[1],C_=c.pts[2],ab=dist(A,B),ac=dist(A,C_),D_=lerp(B,C_,ab/(ab+ac));
  drawPoly(c,[A,B,C_],'ABC',C.c);c.rod(A,D_,C.b,.06);c.ball(D_,C.b,.13);c.label('D',D_.clone().setY(.4).add(P(0,.4)));
  c.info('$\\frac{DB}{DC}='+f2(dist(D_,B)/dist(D_,C_))+'$, $\\frac{AB}{AC}='+f2(ab/ac)+'$ ✓<br>$\\widehat{BAD}='+Math.round(deg(angAt(A,B,D_)))+'^\\circ=\\widehat{DAC}$');}
};
/* ===== Chương V ===== */
MODELS.databars={
 setup:function(c){c.view(v(0,8,11),v(0,1.5,0));c.params.pie=0;var n=['Toán','Văn','Anh','KHTN'];[12,8,6,14].forEach(function(x,i){c.slider('v'+i,n[i],0,20,1,x);});c.button('◔ Cột ↔ Quạt',function(){c.params.pie=1-c.params.pie;c.rebuild();});
  c.hint('chỉnh số học sinh thích từng môn; bấm "Cột ↔ Quạt" để thấy cùng dữ liệu ở hai dạng biểu đồ. Góc ở tâm $=p\\%\\cdot360^\\circ$.');},
 build:function(c,p){var vals=[p.v0,p.v1,p.v2,p.v3],n=['Toán','Văn','Anh','KHTN'],cols=[C.a,C.b,C.c,C.d],S=vals.reduce(function(a,b){return a+b;},0)||1,txt='';
  if(!p.pie){vals.forEach(function(x,i){var h=x*.3;if(h>0)c.box(1.2,h,1.2,cols[i],v(-3+i*2,h/2,0));c.label(n[i],v(-3+i*2,.2,1.3));c.label(String(x),v(-3+i*2,h+.4,0));});}
  else{var a0=0;vals.forEach(function(x,i){var a=x/S*Math.PI*2;if(a>0){var g=new T.CylinderGeometry(3,3,.6,48,1,false,a0,a);var m=c.mesh(g,cols[i]);m.position.y=.3;var mid=a0+a/2;m.position.x=Math.sin(mid)*.15;m.position.z=Math.cos(mid)*.15;c.label(Math.round(x/S*100)+'%',v(Math.sin(mid)*2,1,Math.cos(mid)*2));}a0+=a;});}
  vals.forEach(function(x,i){txt+=n[i]+': $'+f1(x/S*100).replace(',','{,}')+'\\%\\to'+Math.round(x/S*360)+'^\\circ$ &nbsp;';});
  c.info('Tổng $'+S+'$ HS. '+txt);}
};
/* ===== Chương VI ===== */
function plot(c,f,x0,x1,col,skip){var pts=[],segs=[];for(var x=x0;x<=x1+1e-9;x+=.02){var y=f(x);if(!isFinite(y)||Math.abs(y)>6||(skip&&skip(x))){if(pts.length>1)segs.push(pts);pts=[];continue;}pts.push(P(x,-y));}if(pts.length>1)segs.push(pts);segs.forEach(function(s){c.mesh(new T.TubeGeometry(new T.CatmullRomCurve3(s),s.length,.04,6,false),col);});}
function axes(c,s){s=s||6;c.rod(P(-s,0),P(s,0),C.g,.025);c.rod(P(0,-5),P(0,5),C.g,.025);c.label('x',P(s,.4).setY(.3),'#aab');c.label('y',P(.4,-5).setY(.3),'#aab');for(var i=-s;i<=s;i++)if(i)c.label(String(i),P(i,.35).setY(.05),'#889',.28);for(i=-4;i<=4;i++)if(i)c.label(String(i),P(-.35,-i).setY(.05),'#889',.28);}
MODELS.fraction={
 setup:function(c){c.view(v(0,13,.01));c.params.k=0;c.slider('x','x',-5,5,.1,2);c.button('Đổi phân thức',function(){c.params.k=(c.params.k+1)%3;c.rebuild();});
  c.hint('đưa $x$ tới giá trị làm mẫu bằng $0$: phân thức không xác định (điểm rỗng hoặc đồ thị bị đứt).');},
 build:function(c,p){var F=[{n:'\\frac{x^2-1}{x-1}',f:function(x){return (x*x-1)/(x-1);},bad:[1]},{n:'\\frac{2}{x}',f:function(x){return 2/x;},bad:[0]},{n:'\\frac{x}{x+2}',f:function(x){return x/(x+2);},bad:[-2]}][p.k];
  axes(c);plot(c,F.f,-6,6,C.b,function(x){return F.bad.some(function(b){return Math.abs(x-b)<.03;});});
  F.bad.forEach(function(b){var y=F.f(b+1e-6);if(Math.abs(y)<6){var r=new T.Mesh(new T.TorusGeometry(.12,.03,8,20),c.mat(C.red));r.rotation.x=Math.PI/2;r.position.copy(P(b,-y));c.root.add(r);}else c.dash(P(b,-5),P(b,5),C.red);});
  var x=p.x,ok=!F.bad.some(function(b){return Math.abs(x-b)<1e-9;}),y=ok?F.f(x):NaN;
  if(ok&&Math.abs(y)<6)c.ball(P(x,-y),C.e,.13);
  c.info('$'+F.n+'$ xác định khi $x\\ne'+F.bad[0]+'$.<br>'+(ok?'Tại $x='+f1(x).replace(',','{,}')+'$: giá trị $='+f2(y).replace(',','{,}')+'$':'Tại $x='+F.bad[0]+'$: mẫu bằng $0$ — <b>không xác định</b>'));}
};
/* ===== Chương VII ===== */
MODELS.balance={
 setup:function(c){c.view(v(0,4,10),v(0,1.5,0));c.slider('a','a',1,5,1,3);c.slider('b','b',0,8,1,2);c.slider('cc','c',0,4,1,1);c.slider('d','d',0,12,1,8);c.slider('x','Thử x',0,6,.5,1);
  c.hint('phương trình $ax+b=cx+d$ là chiếc cân. Thử các giá trị $x$: khi cân thăng bằng, $x$ chính là nghiệm.');},
 build:function(c,p){var L=p.a*p.x+p.b,Rr=p.cc*p.x+p.d,t=Math.max(-.35,Math.min(.35,(L-Rr)*.04));
  c.box(.3,2,.3,C.g,v(0,1,0));var beam=new T.Group();beam.position.set(0,2.1,0);beam.rotation.z=t;c.root.add(beam);
  var bm=new T.Mesh(new T.BoxGeometry(7,.12,.3),c.mat(C.w));beam.add(bm);
  function pan(side,nx,nu){var g=new T.Group();g.position.set(side*3,-.1,0);beam.add(g);g.rotation.z=-t;var pl=new T.Mesh(new T.CylinderGeometry(1.1,1.1,.08,24),c.mat(C.dark));pl.position.y=-.6;g.add(pl);
   var k=0;for(var i=0;i<nx;i++,k++){var bx=new T.Mesh(new T.BoxGeometry(.4,.4,.4),c.mat(C.a));bx.position.set(-.8+(k%5)*.4,-.35+Math.floor(k/5)*.42,-.2);g.add(bx);}
   k=0;for(i=0;i<nu;i++,k++){var u=new T.Mesh(new T.CylinderGeometry(.13,.13,.2,12),c.mat(C.b));u.position.set(-.8+(k%7)*.27,-.45+Math.floor(k/7)*.22,.3);g.add(u);}}
  pan(-1,p.a,p.b);pan(1,p.cc,p.d);
  var sol=p.a!==p.cc?(p.d-p.b)/(p.a-p.cc):null;
  function cx(k){return k===1?'':String(k);}c.info('$'+cx(p.a)+'x+'+p.b+'='+cx(p.cc)+'x+'+p.d+'$ &nbsp; (khối xanh $=x$, quả cân cam $=1$)<br>Với $x='+f1(p.x).replace(',','{,}')+'$: trái $='+f1(L).replace(',','{,}')+'$, phải $='+f1(Rr).replace(',','{,}')+'$ '+(Math.abs(L-Rr)<1e-9?'— <b>thăng bằng! $x$ là nghiệm</b>':'')+(sol!==null?'<br>Nghiệm: $x=\\frac{d-b}{a-c}='+f2(sol).replace(',','{,}')+'$':'<br>$a=c$: không phải phương trình bậc nhất'));}
};
MODELS.graph={
 setup:function(c){c.view(v(0,13,.01));c.slider('a','a',-3,3,.1,2);c.slider('b','b',-4,4,.1,-1);c.slider('x','x',-4,4,.1,1);
  c.hint('đổi $a$: đường thẳng xoay (độ dốc); đổi $b$: đường thẳng tịnh tiến lên xuống, cắt $Oy$ tại $(0;b)$.');},
 build:function(c,p){axes(c);var f=function(x){return p.a*x+p.b;};plot(c,f,-6,6,C.a);
  c.ball(P(0,-p.b),C.c,.13);if(Math.abs(p.a)>1e-9){var x0=-p.b/p.a;if(Math.abs(x0)<6)c.ball(P(x0,0),C.d,.13);}
  var y=f(p.x);if(Math.abs(y)<5){c.ball(P(p.x,-y),C.e,.14);c.dash(P(p.x,0),P(p.x,-y),C.e);c.dash(P(0,-y),P(p.x,-y),C.e);}
  c.info('$y='+f1(p.a).replace(',','{,}')+'x'+(p.b>=0?'+':'')+f1(p.b).replace(',','{,}')+'$ '+(Math.abs(p.a)<1e-9?'(không là hàm bậc nhất vì $a=0$)':(p.a>0?'— đồng biến':'— nghịch biến'))+'<br>Điểm $('+f1(p.x).replace(',','{,}')+';'+f2(y).replace(',','{,}')+')$; cắt $Oy$ tại $(0;'+f1(p.b).replace(',','{,}')+')$');}
};
MODELS.slope={
 setup:function(c){c.view(v(0,13,.01));c.slider('a1','a₁',-3,3,.1,1);c.slider('b1','b₁',-3,3,.1,1);c.slider('a2','a₂',-3,3,.1,1);c.slider('b2','b₂',-3,3,.1,-2);
  c.hint('cho $a_1=a_2$, $b_1\\ne b_2$: hai đường song song. Cho $a_1\\ne a_2$: chúng cắt nhau. Góc tạo với $Ox$ nhọn khi $a>0$, tù khi $a<0$.');},
 build:function(c,p){axes(c);plot(c,function(x){return p.a1*x+p.b1;},-6,6,C.a);plot(c,function(x){return p.a2*x+p.b2;},-6,6,C.b);
  var st,eq=Math.abs(p.a1-p.a2)<1e-9;if(eq&&Math.abs(p.b1-p.b2)<1e-9)st='trùng nhau';else if(eq)st='<b>song song</b>';else{var x=(p.b2-p.b1)/(p.a1-p.a2),y=p.a1*x+p.b1;st='cắt nhau tại $('+f2(x).replace(',','{,}')+';'+f2(y).replace(',','{,}')+')$';if(Math.abs(x)<6&&Math.abs(y)<5)c.ball(P(x,-y),C.e,.14);}
  function al(a){var t=deg(Math.atan(a));return t<0?t+180:t;}
  c.info('<span style="color:#4f8cff">$d_1$</span>: góc với $Ox\\approx'+Math.round(al(p.a1))+'^\\circ$; <span style="color:#ff9f43">$d_2$</span>: $\\approx'+Math.round(al(p.a2))+'^\\circ$<br>Hai đường thẳng '+st);}
};
/* ===== Chương VIII ===== */
var PIPS={1:[[0,0]],2:[[-1,-1],[1,1]],3:[[-1,-1],[0,0],[1,1]],4:[[-1,-1],[1,-1],[-1,1],[1,1]],5:[[-1,-1],[1,-1],[0,0],[-1,1],[1,1]],6:[[-1,-1],[1,-1],[-1,0],[1,0],[-1,1],[1,1]]};
function makeDie(c){var g=new T.Group(),s=1.2;var m=new T.Mesh(new T.BoxGeometry(s,s,s),c.mat(0xfafafa));g.add(m);
 var faces=[[1,v(0,1,0)],[6,v(0,-1,0)],[2,v(1,0,0)],[5,v(-1,0,0)],[3,v(0,0,1)],[4,v(0,0,-1)]];
 faces.forEach(function(f){var n=f[1];PIPS[f[0]].forEach(function(q){var d=new T.Mesh(new T.SphereGeometry(.09,10,8),c.mat(f[0]===1?0xd63031:0x222222));var u=n.y?v(1,0,0):v(0,1,0),w=new T.Vector3().crossVectors(n,u);d.position.copy(n.clone().multiplyScalar(s/2)).add(u.clone().multiplyScalar(q[0]*.3)).add(w.clone().multiplyScalar(q[1]*.3));g.add(d);});});
 return g;}
var UPQ={1:[0,0],6:[Math.PI,0],2:[0,Math.PI/2],5:[0,-Math.PI/2],3:[-Math.PI/2,0],4:[Math.PI/2,0]};
MODELS.dice={
 setup:function(c){c.view(v(0,7,10),v(0,1.5,0));c.cnt=[0,0,0,0,0,0];c.ev=0;c.spin=0;c.face=1;
  function roll(n){for(var i=0;i<n;i++){var f=1+Math.floor(Math.random()*6);c.cnt[f-1]++;c.face=f;}c.spin=1;c.rebuild();}
  c.button('🎲 Gieo 1 lần',function(){roll(1);});c.button('Gieo 100 lần',function(){roll(100);});c.button('Xóa',function(){c.cnt=[0,0,0,0,0,0];c.rebuild();});
  c.button('Đổi biến cố',function(){c.ev=(c.ev+1)%3;c.rebuild();});
  c.ticks.push(function(dt){if(c.die&&c.spin>0){c.spin=Math.max(0,c.spin-dt*1.5);var q=UPQ[c.face];c.die.rotation.set(q[0]+c.spin*9,c.spin*7,q[1]+c.spin*5);c.die.position.y=2.2+Math.sin(c.spin*Math.PI)*1.5;}});
  c.hint('gieo nhiều lần: tần suất của mỗi mặt (cột) tiến dần tới $\\frac16\\approx0{,}17$ (vạch trắng).');},
 reset:function(c){c.cnt=[0,0,0,0,0,0];},
 build:function(c){c.die=makeDie(c);c.root.add(c.die);var q=UPQ[c.face];c.die.rotation.set(q[0],0,q[1]);c.die.position.set(-4,2.2,0);
  var N=c.cnt.reduce(function(a,b){return a+b;},0),E=[{n:'số chấm chẵn',f:[2,4,6]},{n:'số chấm lớn hơn 4',f:[5,6]},{n:'số chấm là số nguyên tố',f:[2,3,5]}][c.ev];
  c.cnt.forEach(function(k,i){var r=N?k/N:0,h=r*12;var on=E.f.indexOf(i+1)>=0;if(h>0)c.box(.7,h,.7,on?C.b:C.a,v(-1+i*1,h/2,0));c.label(String(i+1),v(-1+i,.2,.8));});
  c.rod(v(-1.5,2,0),v(4.5,2,0),C.w,.02);
  var fav=E.f.reduce(function(s,f){return s+c.cnt[f-1];},0);
  c.info('Đã gieo $'+N+'$ lần. Biến cố: '+E.n+' (cột cam).<br>Xác suất thực nghiệm $='+(N?f2(fav/N).replace(',','{,}'):'—')+'$; xác suất $=\\frac{'+E.f.length+'}{6}\\approx'+f2(E.f.length/6).replace(',','{,}')+'$');}
};
MODELS.coins={
 setup:function(c){c.view(v(0,7,10),v(0,1.5,0));c.hist=[];c.h=0;c.flip=0;c.side=1;
  function flip(n){for(var i=0;i<n;i++){var s=Math.random()<.5?1:0;c.h+=s;c.hist.push(c.h/(c.hist.length+1));c.side=s;}c.flip=1;c.rebuild();}
  c.button('🪙 Tung 1 lần',function(){flip(1);});c.button('Tung 100 lần',function(){flip(100);});c.button('Tung 1000 lần',function(){flip(1000);});c.button('Xóa',function(){c.hist=[];c.h=0;c.rebuild();});
  c.ticks.push(function(dt){if(c.coin&&c.flip>0){c.flip=Math.max(0,c.flip-dt*1.5);c.coin.rotation.x=(c.side?0:Math.PI)+c.flip*20;c.coin.position.y=1.5+Math.sin(c.flip*Math.PI)*2;}});
  c.hint('tung càng nhiều lần, đường xác suất thực nghiệm của mặt Ngửa càng sát đường $0{,}5$.');},
 reset:function(c){c.hist=[];c.h=0;},
 build:function(c){var g=new T.Group();var body=new T.Mesh(new T.CylinderGeometry(.9,.9,.12,40),c.mat(0xf5c542,{metalness:.6,roughness:.3}));g.add(body);
  c.root.add(g);c.coin=g;g.position.set(-5,1.5,0);g.rotation.x=c.side?0:Math.PI;c.label(c.side?'N':'S',v(-5,2.6,0));
  var n=c.hist.length,W=8,H=4;c.rod(v(-3,0,0),v(-3+W,0,0),C.g,.02);c.rod(v(-3,0,0),v(-3,H,0),C.g,.02);c.rod(v(-3,H/2,0),v(-3+W,H/2,0),C.w,.015);c.label('0,5',v(-3.5,H/2,0),'#ccc',.3);c.label('1',v(-3.4,H,0),'#ccc',.3);
  if(n>1){var pts=[],step=Math.max(1,Math.floor(n/200));for(var i=0;i<n;i+=step)pts.push(v(-3+W*i/(n-1),c.hist[i]*H,0));pts.push(v(-3+W,c.hist[n-1]*H,0));var g2=new T.BufferGeometry().setFromPoints(pts);c.root.add(new T.Line(g2,new T.LineBasicMaterial({color:C.b})));}
  c.info('Số lần tung: $'+n+'$, số lần Ngửa: $'+c.h+'$<br>Xác suất thực nghiệm $='+(n?f2(c.h/n).replace(',','{,}'):'—')+'$ &nbsp; (xác suất $=0{,}5$)');}
};
/* ===== Chương IX ===== */
MODELS.similar={
 setup:function(c){c.view(v(0,12,4));c.slider('k','Tỉ số k',.3,2,.05,1.5);c.slider('r','Xoay',0,360,5,0);c.slider('A','Góc A',30,120,1,60);
  c.hint('đổi $k$ và xoay: các góc tương ứng không đổi, các cạnh tỉ lệ $k$, diện tích tỉ lệ $k^2$.');},
 build:function(c,p){var a=p.A*Math.PI/180,base=[P(0,0),P(2.4,0),P(1.6*Math.cos(a),-1.6*Math.sin(a))];
  var t1=base.map(function(q){return q.clone().add(P(-5,1));});
  var rr=p.r*Math.PI/180,t2=base.map(function(q){var x=q.x*p.k,z=q.z*p.k;return P(x*Math.cos(rr)-z*Math.sin(rr)+1.5,x*Math.sin(rr)+z*Math.cos(rr)+1);});
  drawPoly(c,t1,'ABC',C.a);drawPoly(c,t2,["A'","B'","C'"],C.b);
  c.info('$\\triangle A\'B\'C\'\\backsim\\triangle ABC$, $k='+f2(p.k).replace(',','{,}')+'$ &nbsp; $\\frac{A\'B\'}{AB}='+f2(dist(t2[0],t2[1])/dist(t1[0],t1[1])).replace(',','{,}')+'$, $\\frac{B\'C\'}{BC}='+f2(dist(t2[1],t2[2])/dist(t1[1],t1[2])).replace(',','{,}')+'$<br>$\\hat A=\\hat A\'='+p.A+'^\\circ$ &nbsp; Tỉ số diện tích $=k^2='+f2(p.k*p.k).replace(',','{,}')+'$');}
};
MODELS.pythagoras={
 setup:function(c){c.view(v(0,13,5));c.slider('a','AB',1,4,.1,3);c.slider('b','AC',1,4,.1,4);c.slider('h','Độ dày',0.1,1.5,.05,.3);
  c.hint('thể tích (diện tích) khối trên cạnh huyền luôn bằng tổng hai khối trên hai cạnh góc vuông: $BC^2=AB^2+AC^2$.');},
 build:function(c,p){var A=P(0,0),B=P(0,-p.a),C_=P(p.b,0),o=P(-p.b/3,p.a/3);[A,B,C_].forEach(function(q){q.add(o);});
  function sq(P1,P2,col,lab){var d=P2.clone().sub(P1),n=P(d.z,-d.x);var cen=centroid([A,B,C_]);var mid=lerp(P1,P2,.5);if(n.dot(mid.clone().sub(cen))<0)n.negate();var q=[P1,P2,P2.clone().add(n),P1.clone().add(n)];c.poly(q,col,p.h*.6,0,{opacity:.85});c.label(lab,centroid(q).setY(p.h+.3));}
  sq(A,B,C.a,f1(p.a*p.a));sq(A,C_,C.c,f1(p.b*p.b));sq(B,C_,C.b,f1(p.a*p.a+p.b*p.b));drawPoly(c,[A,B,C_],'ABC',C.w);
  var bc=Math.sqrt(p.a*p.a+p.b*p.b);
  c.info('$AB^2+AC^2='+f1(p.a*p.a).replace(',','{,}')+'+'+f1(p.b*p.b).replace(',','{,}')+'='+f1(bc*bc).replace(',','{,}')+'=BC^2$<br>$BC='+f2(bc).replace(',','{,}')+'$');}
};
MODELS.homothety={
 setup:function(c){c.view(v(0,12,4));c.slider('k','Tỉ số k',.3,2.5,.05,2);c.pts=[P(-1.5,-1),P(0,-1.8),P(1,-.6),P(-.5,.2)];c.draggable(c.pts);
  c.hint('kéo các đỉnh hình xanh; hình cam là ảnh qua phép vị tự tâm $O$, $OM\'=k\\cdot OM$.');},
 reset:function(c){c.pts.splice(0,4,P(-1.5,-1),P(0,-1.8),P(1,-.6),P(-.5,.2));},
 build:function(c,p){var O=P(-4,2.5),img=c.pts.map(function(q){return O.clone().add(q.clone().sub(O).multiplyScalar(p.k));});
  c.ball(O,C.red,.15);c.label('O',O.clone().setY(.4));c.pts.forEach(function(q,i){c.dash(O,img[i],C.g);});
  drawPoly(c,c.pts,'MNPQ',C.a);drawPoly(c,img,["M'","N'","P'","Q'"],C.b);
  c.info('$\\frac{OM\'}{OM}='+f2(p.k).replace(',','{,}')+'$ &nbsp; $\\frac{M\'N\'}{MN}='+f2(dist(img[0],img[1])/dist(c.pts[0],c.pts[1])).replace(',','{,}')+'$ — hai hình đồng dạng phối cảnh');}
};
/* ===== Chương X ===== */
function pyramid(c,p,n){
 var a=p.a,h=p.h,u=p.u,R=a/(2*Math.sin(Math.PI/n)),r=a/(2*Math.tan(Math.PI/n)),base=[];
 for(var i=0;i<n;i++){var t=2*Math.PI*i/n+(n===4?Math.PI/4:-Math.PI/2);base.push(P(R*Math.cos(t),R*Math.sin(t)));}
 var d=Math.sqrt(h*h+r*r),S=v(0,h,0);
 c.poly(base,C.a,.04,0,{opacity:.9});
 for(i=0;i<n;i++){var A=base[i],B=base[(i+1)%n],M=lerp(A,B,.5),out=M.clone().setLength(1);
  // khi mở: đỉnh của mặt bên quay quanh cạnh đáy xuống mặt phẳng
    var ang0=Math.atan2(h,r),ang=(Math.PI-ang0)*(1-u);var apex=M.clone().add(out.clone().multiplyScalar(d*Math.cos(ang))).add(v(0,d*Math.sin(ang),0));
  var g=new T.BufferGeometry().setFromPoints([A,B,apex]);g.computeVertexNormals();c.mesh(g,i%2?C.b:C.e,{side:T.DoubleSide,transparent:true,opacity:.8});
  c.rod(A,apex,C.w,.03);c.rod(B,apex,C.w,.03);c.rod(A,B,C.w,.03);
  if(i===0){c.dash(M,apex,C.red);}}
 if(u<.02){c.dash(S,v(0,0,0),C.f);c.ball(S,C.e,.1);c.label('S',S.clone().add(v(0,.4,0)));c.label('h',v(.25,h/2,0),'#48dbfb',.35);}
 var Sd=n===3?a*a*Math.sqrt(3)/4:a*a,pp=n*a/2;
 return {d:d,Sxq:pp*d,V:Sd*h/3,Sd:Sd};
}
function pyrSetup(c){c.view(v(6,6,8),v(0,1.2,0));c.slider('a','Cạnh đáy a',1,5,.1,3);c.slider('h','Chiều cao h',1,5,.1,3);c.slider('u','Mở hình',0,1,.02,0);
 c.hint('kéo "Mở hình" để trải các mặt bên thành hình khai triển; trung đoạn $d$ (đỏ) là chiều cao mỗi mặt bên.');}
MODELS.pyr3={setup:pyrSetup,build:function(c,p){var r=pyramid(c,p,3);c.info('Hình chóp tam giác đều: $d='+f2(r.d).replace(',','{,}')+'$, $S_{xq}=p\\cdot d='+f2(r.Sxq).replace(',','{,}')+'$<br>$S_{đáy}='+f2(r.Sd).replace(',','{,}')+'$, $V=\\frac13S_{đáy}h='+f2(r.V).replace(',','{,}')+'$');}};
MODELS.pyr4={setup:pyrSetup,build:function(c,p){var r=pyramid(c,p,4);c.info('Hình chóp tứ giác đều: $d=\\sqrt{h^2+(a/2)^2}='+f2(r.d).replace(',','{,}')+'$, $S_{xq}='+f2(r.Sxq).replace(',','{,}')+'$<br>$V=\\frac13a^2h='+f2(r.V).replace(',','{,}')+'$');}};
/* ===== Trải nghiệm ===== */
MODELS.interest={
 setup:function(c){c.view(v(0,7,12),v(0,2,0));c.slider('A','Gốc (triệu)',10,100,5,50);c.slider('r','Lãi %/năm',1,15,.5,8);c.slider('n','Số năm',1,10,1,6);
  c.hint('so sánh cột xanh (lãi kép) với cột cam (lãi đơn): năm càng nhiều, chênh lệch càng lớn.');},
 build:function(c,p){var r=p.r/100,mx=p.A*Math.pow(1+r,p.n),sc=5/mx;for(var i=0;i<=p.n;i++){var k=p.A*Math.pow(1+r,i),s=p.A*(1+i*r),x=-5+i*(10/p.n);c.box(.35,k*sc,.5,C.a,v(x-.2,k*sc/2,0));c.box(.35,s*sc,.5,C.b,v(x+.2,s*sc/2,0));c.label(String(i),v(x,.2,.7),'#ccc',.3);}
  c.info('Sau $'+p.n+'$ năm: lãi kép $T=A(1+r)^n='+f2(mx).replace(',','{,}')+'$ triệu; lãi đơn $'+f2(p.A*(1+p.n*r)).replace(',','{,}')+'$ triệu');}
};
MODELS.heights={
 setup:function(c){c.view(v(2,6,12),v(2,2,0));c.slider('H','Cây cao',2,8,.1,6);c.slider('s','Cọc cao',.5,2,.1,1);c.slider('g','Góc nắng',20,70,1,45);
  c.hint('đổi góc nắng: bóng dài ra hay ngắn lại, nhưng tỉ số chiều cao : bóng của cây và cọc luôn bằng nhau (hai tam giác đồng dạng).');},
 build:function(c,p){var t=Math.tan(p.g*Math.PI/180),L=p.H/t,l=p.s/t;
  c.mesh(new T.CylinderGeometry(.15,.2,p.H,10),0x8d5524).position.set(-4,p.H/2,0);var cr=c.mesh(new T.SphereGeometry(1,16,12),0x27ae60);cr.position.set(-4,p.H,0);
  c.rod(v(-4,0,0),v(-4+L,0,0),0x333333,.08);c.dash(v(-4,p.H,0),v(-4+L,0,0),C.e);
  c.rod(v(-4,0,2),v(-4,p.s,2),C.w,.05);c.rod(v(-4,0,2),v(-4+l,0,2),0x333333,.06);c.dash(v(-4,p.s,2),v(-4+l,0,2),C.e);
  c.info('Bóng cây $='+f2(L).replace(',','{,}')+'$ m, bóng cọc $='+f2(l).replace(',','{,}')+'$ m<br>$\\frac{H}{\\text{bóng cây}}=\\frac{h}{\\text{bóng cọc}}='+f2(t).replace(',','{,}')+'$ ⇒ $H=h\\cdot\\frac{\\text{bóng cây}}{\\text{bóng cọc}}$');}
};

window.T8M={mount:mount,makeCtx:makeCtx,models:MODELS,glOK:glOK};
})();
