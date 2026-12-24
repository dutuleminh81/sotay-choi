/* Sách 3D — cuốn sách Toán 9 đặt trên bàn học: trang trái là lý thuyết,
   trang phải là mô hình 3D nổi lên từ trang sách. Dùng three.js + CSS3DRenderer. */
(function(){
'use strict';
var T=window.THREE, D=window.T8DATA;
var W=10, H=13.5, TH=.6, BOARD=.14, OVER=.35, TOP=BOARD+TH;   // kích thước sách (đơn vị cảnh)
var PX=50;                                                        // 1 đơn vị = 50px trên trang HTML
var PLATE={x:W/2, z:-2.25, w:W-1.0, d:7.3};
var CAP={z:4.0, h:4.5};
var MT={lineeq:"Nghiệm của phương trình bậc nhất hai ẩn",system:"Hệ phương trình và giao điểm hai đường thẳng",meet:"Hai xe đi ngược chiều",prodzero:"Phương trình tích",ineq:"Tính chất của bất đẳng thức",ineqsol:"Tập nghiệm trên trục số",sqrt:"Căn bậc hai và hình vuông",sqrtmul:"Căn của một tích",spiral:"Xoắn ốc căn bậc hai",cbrt:"Căn bậc ba và hình lập phương",trig:"Tỉ số lượng giác của góc nhọn",tower:"Đo chiều cao tháp",circle9:"Đường tròn và vị trí của điểm",chord:"Cung, dây và góc ở tâm",sector:"Hình quạt tròn, hình vành khuyên",linecircle:"Đường thẳng và đường tròn",twocircles:"Hai đường tròn",parabola:"Đồ thị hàm số y = ax²",quadratic:"Phương trình bậc hai và đồ thị",viete:"Tìm hai số biết tổng và tích",garden:"Bài toán mảnh vườn",freqbars:"Biểu đồ tần số",relfreq:"Biểu đồ tần số tương đối",histo:"Dữ liệu ghép nhóm",twodice:"Không gian mẫu khi gieo hai xúc xắc",urn:"Lấy bi ngẫu nhiên từ hộp",inscribed:"Góc nội tiếp và góc ở tâm",circumin:"Đường tròn ngoại tiếp, nội tiếp tam giác",cyclic:"Tứ giác nội tiếp",regular:"Đa giác đều và phép quay",cylcone:"Hình trụ và hình nón",sphere:"Hình cầu và mặt cắt",mix:"Pha chế dung dịch",gene:"Lai một cặp tính trạng"};
var LS='toan9.v1.book.';
var S=null; // trạng thái khi sách đang mở

function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function math(el){if(window.renderMathInElement)renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false});}
function chapOf(n){for(var i=0;i<D.chapters.length;i++)if(D.chapters[i].n===n)return D.chapters[i];}
function chapName(c){return c.n<=10?'Chương '+c.code+' · '+c.title:c.title;}
function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;}
function easeBack(t){var c1=1.5,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2);}
function v3(x,y,z){return new T.Vector3(x,y,z);}
function canvas(w,h){var c=document.createElement('canvas');c.width=w;c.height=h;return c;}
function tex(c,o){var t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.center.set(.5,.5);if(o)Object.assign(t,o);return t;}
function mat(c,o){return new T.MeshStandardMaterial(Object.assign({color:c,roughness:.7,metalness:0},o||{}));}
function mesh(g,m,sh){var x=new T.Mesh(g,m);if(sh!==false){x.castShadow=true;x.receiveShadow=true;}return x;}

/* ---------------- Kết cấu vẽ bằng canvas ---------------- */
function woodTexture(){
  var w=2048,h=1024,c=canvas(w,h),g=c.getContext('2d'),img=g.createImageData(w,h),d=img.data;
  var n=7,ph=h/n,base=[],joint=[],i;
  var r=mulberry(7);
  for(i=0;i<n;i++){base.push([178+r()*22,118+r()*18,70+r()*12]);joint.push(200+r()*1600);}
  for(var y=0;y<h;y++){var pi=Math.floor(y/ph),yy=y-pi*ph,b=base[pi];
    for(var x=0;x<w;x++){
      var gr=Math.sin((yy*.33+10*Math.sin(x*.0019+pi*3.1)+4*Math.sin(x*.0087+pi*1.7))*.6);
      var f=1+.075*gr+.03*Math.sin(x*.045+yy*.8+pi);
      if(yy<2.5||yy>ph-2.5)f*=.55;
      if(Math.abs(x-joint[pi])<2)f*=.6;
      var s=x+y*.9; f*=1+.14*Math.exp(-Math.pow((s-1250)/170,2))+.1*Math.exp(-Math.pow((s-1650)/110,2));
      var k=(y*w+x)*4;d[k]=Math.min(255,b[0]*f);d[k+1]=Math.min(255,b[1]*f);d[k+2]=Math.min(255,b[2]*f);d[k+3]=255;}}
  g.putImageData(img,0,0);return tex(c);
}
function mulberry(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function paperCanvas(side,pno){
  var c=canvas(1000,1350),g=c.getContext('2d');
  g.fillStyle='#f7eedb';g.fillRect(0,0,1000,1350);
  var r=mulberry(pno||3);for(var i=0;i<2500;i++){g.fillStyle='rgba(120,90,40,'+(r()*.05)+')';g.fillRect(r()*1000,r()*1350,1.5,1.5);}
  var gx=side==='R'?0:1000, gr=g.createLinearGradient(gx,0,side==='R'?110:890,0);
  gr.addColorStop(0,'rgba(110,80,40,.30)');gr.addColorStop(1,'rgba(110,80,40,0)');g.fillStyle=gr;g.fillRect(side==='R'?0:890,0,110,1350);
  var ox=side==='R'?1000:0, go=g.createLinearGradient(ox,0,side==='R'?960:40,0);
  go.addColorStop(0,'rgba(110,80,40,.12)');go.addColorStop(1,'rgba(110,80,40,0)');g.fillStyle=go;g.fillRect(side==='R'?960:0,0,40,1350);
  if(side==='R'&&pno){
    g.fillStyle='#8a7a66';g.font='italic 30px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.textAlign='right';g.fillText('Sách 3D · Toán 9',930,62);
    g.strokeStyle='rgba(138,122,102,.35)';g.lineWidth=2;g.beginPath();g.moveTo(70,82);g.lineTo(930,82);g.stroke();
    g.font='30px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.fillText(String(pno),930,1305);
  }
  return c;
}
function edgeTexture(){
  var c=canvas(64,256),g=c.getContext('2d');g.fillStyle='#efe3c8';g.fillRect(0,0,64,256);
  for(var y=0;y<256;y+=3){g.fillStyle='rgba(150,120,80,'+(.12+.1*Math.random())+')';g.fillRect(0,y,64,1);}
  return tex(c);
}
function coverTexture(){
  var w=1035,h=1420,c=canvas(w,h),g=c.getContext('2d');
  var bg=g.createLinearGradient(0,0,w,h);bg.addColorStop(0,'#1f558f');bg.addColorStop(1,'#14305a');g.fillStyle=bg;g.fillRect(0,0,w,h);
  g.strokeStyle='rgba(255,255,255,.07)';g.lineWidth=1;
  for(var x=0;x<w;x+=34){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke();}
  for(var y=0;y<h;y+=34){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();}
  var Y='#f7c948',Wt='#ffffff';
  g.fillStyle=Wt;g.font='bold 34px "Segoe UI",system-ui,sans-serif';g.textAlign='left';g.fillText('SÁCH 3D TƯƠNG TÁC',70,105);
  g.beginPath();g.arc(930,95,48,0,7);g.fillStyle=Y;g.fill();g.fillStyle='#14305a';g.font='bold 38px "Segoe UI",system-ui,sans-serif';g.textAlign='center';g.fillText('3D',930,109);
  // hệ trục và parabol y = ax²
  g.save();g.translate(250,440);g.strokeStyle='rgba(255,255,255,.85)';g.lineWidth=3;
  arrow(g,-160,0,180,0);arrow(g,0,70,0,-260);
  g.fillStyle=Wt;g.font='italic 26px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.fillText('x',182,30);g.fillText('y',14,-250);g.fillText('O',-28,30);
  g.strokeStyle=Y;g.lineWidth=6;g.beginPath();for(var q=-130;q<=130;q+=5){var yy=-q*q/75;q===-130?g.moveTo(q,yy):g.lineTo(q,yy);}g.stroke();
  g.fillStyle=Y;g.font='italic 32px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.fillText('y = ax²',95,-235);g.restore();
  // đường tròn với góc nội tiếp
  g.save();g.translate(740,370);g.lineWidth=3;g.strokeStyle=Wt;g.beginPath();g.arc(0,0,150,0,7);g.stroke();
  var pA=[-120,90],pB=[120,90],pM=[-45,-143];g.strokeStyle='rgba(255,255,255,.7)';line(g,[0,0],pA);line(g,[0,0],pB);g.strokeStyle=Y;g.lineWidth=5;line(g,pM,pA);line(g,pM,pB);
  g.fillStyle=Wt;g.beginPath();g.arc(0,0,6,0,7);g.fill();g.font='italic 28px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.fillText('O',0,-14);g.fillText('A',-148,112);g.fillText('B',146,112);g.fillText('M',-55,-160);g.restore();
  // hình trụ và hình cầu
  g.save();g.translate(800,790);g.strokeStyle=Wt;g.lineWidth=3;
  g.beginPath();g.ellipse(-90,-150,60,18,0,0,7);g.stroke();line(g,[-150,-150],[-150,20]);line(g,[-30,-150],[-30,20]);g.beginPath();g.ellipse(-90,20,60,18,0,0,Math.PI);g.stroke();
  g.setLineDash([9,8]);g.beginPath();g.ellipse(-90,20,60,18,0,Math.PI,2*Math.PI);g.stroke();g.setLineDash([]);
  g.strokeStyle=Y;g.beginPath();g.arc(90,-60,85,0,7);g.stroke();g.beginPath();g.ellipse(90,-60,85,24,0,0,Math.PI);g.stroke();g.setLineDash([9,8]);g.beginPath();g.ellipse(90,-60,85,24,0,Math.PI,2*Math.PI);g.stroke();g.setLineDash([]);g.restore();
  // công thức
  g.fillStyle=Y;g.font='italic 40px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.textAlign='left';g.fillText('ax² + bx + c = 0,  Δ = b² − 4ac',70,640);
  // biểu đồ cột nhỏ
  g.save();g.translate(80,860);[70,120,90,150,110].forEach(function(hh,i){g.fillStyle=i===3?Y:'rgba(255,255,255,.75)';g.fillRect(i*44,-hh,30,hh);});g.fillStyle=Wt;g.fillRect(-6,0,230,3);g.restore();
  // tiêu đề
  g.fillStyle=Wt;g.font='bold 250px Cambria,"Times New Roman","Noto Serif","DejaVu Serif",serif';g.textAlign='left';g.fillText('Toán 9',60,1130);
  g.fillStyle=Y;g.font='bold 36px "Segoe UI",system-ui,sans-serif';
  spaced(g,'KẾT NỐI TRI THỨC VỚI CUỘC SỐNG',75,1195,4);
  g.fillStyle='rgba(0,0,0,.25)';g.fillRect(0,1250,w,170);
  g.fillStyle=Wt;g.font='bold 32px "Segoe UI",system-ui,sans-serif';spaced(g,'TỰ HỌC · 10 CHƯƠNG · 32 BÀI',70,1325,3);
  g.textAlign='right';g.font='30px "Segoe UI",system-ui,sans-serif';g.fillText('Lý thuyết + mô hình 3D',w-60,1325);
  var VV=window.T8VER||{author:'GV. Lê Minh Du Tử',v:''};
  g.textAlign='left';g.fillStyle=Y;g.font='bold 30px "Segoe UI",system-ui,sans-serif';g.fillText('Tác giả: '+VV.author,72,1385);
  g.textAlign='right';g.fillStyle='rgba(255,255,255,.8)';g.font='26px "Segoe UI",system-ui,sans-serif';if(VV.v)g.fillText('Phiên bản '+VV.v,w-60,1385);
  // gáy sách tối
  var sp=g.createLinearGradient(0,0,40,0);sp.addColorStop(0,'rgba(0,0,0,.35)');sp.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=sp;g.fillRect(0,0,40,h);
  return tex(c);
  function arrow(g,x0,y0,x1,y1){g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();var an=Math.atan2(y1-y0,x1-x0);g.beginPath();g.moveTo(x1,y1);g.lineTo(x1-16*Math.cos(an-.4),y1-16*Math.sin(an-.4));g.moveTo(x1,y1);g.lineTo(x1-16*Math.cos(an+.4),y1-16*Math.sin(an+.4));g.stroke();}
  function line(g,p,q){g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(q[0],q[1]);g.stroke();}
  function spaced(g,t,x,y,sp){if('letterSpacing' in g){g.letterSpacing=sp+'px';g.fillText(t,x,y);g.letterSpacing='0px';}else g.fillText(t,x,y);}
}
function rulerTexture(){
  var c=canvas(1200,140),g=c.getContext('2d');g.fillStyle='#f3e2b3';g.fillRect(0,0,1200,140);
  g.fillStyle='#3a2f20';g.font='22px sans-serif';g.textAlign='center';
  for(var i=0;i<=200;i++){var x=40+i*5.6,L=i%10===0?42:(i%5===0?30:18);g.fillRect(x,0,1.6,L);if(i%10===0)g.fillText(String(i/10),x,70);}
  return tex(c);
}

/* ---------------- Dựng bàn học và đồ vật ---------------- */
function buildDesk(scene){
  var desk=mesh(new T.PlaneGeometry(96,48),new T.MeshStandardMaterial({map:woodTexture(),roughness:.8}),false);
  desk.rotation.x=-Math.PI/2;desk.receiveShadow=true;desk.position.z=-4;scene.add(desk);
  // cốc bút
  var cup=new T.Group();cup.position.set(-17.5,0,-9.5);scene.add(cup);
  cup.add(mesh(new T.CylinderGeometry(1.35,1.25,3.2,32,1,true),mat(0xd2553f,{side:T.DoubleSide})));cup.children[0].position.y=1.6;
  var bot=mesh(new T.CylinderGeometry(1.25,1.25,.15,32),mat(0xb8432f));bot.position.y=.08;cup.add(bot);
  [[0xf2c230,.3,.2,-.2],[0x3d7dd8,-.35,-.25,.15],[0x2fa36b,.1,-.45,.25],[0xf28c28,-.2,.4,-.1]].forEach(function(p,i){
    var pen=new T.Group();var body=mesh(new T.CylinderGeometry(.14,.14,4.6,6),mat(p[0]));body.position.y=2.3;pen.add(body);
    var tip=mesh(new T.ConeGeometry(.14,.45,6),mat(0xe8c99a));tip.position.y=4.82;pen.add(tip);
    pen.position.set(p[1],.15,p[2]);pen.rotation.z=p[3];pen.rotation.x=p[2]*.5;cup.add(pen);});
  // chồng sách
  var st=new T.Group();st.position.set(-9.5,0,-13);st.rotation.y=.18;scene.add(st);
  [[0x3d6fb6,0,.0],[0xe7b53c,.25,.12],[0xd9573f,-.1,-.08]].forEach(function(b,i){var bk=smallBook(b[0],7,1.0,4.8);bk.position.set(b[1],i*1.02,0);bk.rotation.y=b[2];st.add(bk);});
  // cốc nước và đĩa
  var mug=new T.Group();mug.position.set(16.5,0,-9.5);scene.add(mug);
  var sau=mesh(new T.CylinderGeometry(2.4,2.1,.18,40),mat(0xfaf7f0,{roughness:.35}));sau.position.y=.09;mug.add(sau);
  var body=mesh(new T.CylinderGeometry(1.25,1.15,2.5,40,1,true),mat(0xfaf7f0,{roughness:.35,side:T.DoubleSide}));body.position.y=1.45;mug.add(body);
  var tea=mesh(new T.CircleGeometry(1.18,40),mat(0x7b4a2a,{roughness:.2}),false);tea.rotation.x=-Math.PI/2;tea.position.y=2.4;mug.add(tea);
  var band=mesh(new T.CylinderGeometry(1.27,1.25,.25,40,1,true),mat(0x3d6fb6));band.position.y=2.25;mug.add(band);
  var hd=mesh(new T.TorusGeometry(.6,.14,12,24,Math.PI),mat(0xfaf7f0,{roughness:.35}));hd.rotation.z=-Math.PI/2;hd.position.set(1.2,1.5,0);mug.add(hd);
  // chậu xương rồng
  var pot=new T.Group();pot.position.set(10.5,0,-14);scene.add(pot);
  var pp=mesh(new T.CylinderGeometry(1.2,.9,1.8,24),mat(0xc2693e));pp.position.y=.9;pot.add(pp);
  var soil=mesh(new T.CircleGeometry(1.1,24),mat(0x4b3621),false);soil.rotation.x=-Math.PI/2;soil.position.y=1.81;pot.add(soil);
  var cg=mat(0x4f9a4a,{roughness:.6});
  var c1=mesh(new T.CapsuleGeometry(.55,1.9,8,16),cg);c1.position.y=3.0;pot.add(c1);
  var c2=mesh(new T.CapsuleGeometry(.3,.7,6,12),cg);c2.position.set(.75,3.1,0);c2.rotation.z=-.5;pot.add(c2);
  var c3=mesh(new T.CapsuleGeometry(.28,.6,6,12),cg);c3.position.set(-.7,2.7,0);c3.rotation.z=.6;pot.add(c3);
  // giấy ghi chú
  var n1=mesh(new T.BoxGeometry(2.6,.04,2.6),mat(0xf9e27a));n1.position.set(3,.02,-10.8);n1.rotation.y=.12;scene.add(n1);
  var n2=mesh(new T.BoxGeometry(2.8,.04,2.1),mat(0xfffbf0));n2.position.set(6.2,.03,-11.3);n2.rotation.y=-.08;scene.add(n2);
  // thước kẻ
  var rl=mesh(new T.BoxGeometry(13,.08,1.4),[mat(0xe8d39b),mat(0xe8d39b),new T.MeshStandardMaterial({map:rulerTexture(),roughness:.5}),mat(0xe8d39b),mat(0xe8d39b),mat(0xe8d39b)]);
  rl.position.set(16.5,.04,3);rl.rotation.y=Math.PI/2-.25;scene.add(rl);
  // ê-ke
  var sh=new T.Shape();sh.moveTo(0,0);sh.lineTo(6,0);sh.lineTo(0,4);sh.lineTo(0,0);
  var hole=new T.Path();hole.moveTo(1,.8);hole.lineTo(3.4,.8);hole.lineTo(1,2.4);hole.lineTo(1,.8);sh.holes.push(hole);
  var tg=new T.ExtrudeGeometry(sh,{depth:.08,bevelEnabled:false});tg.rotateX(-Math.PI/2);
  var tri=mesh(tg,new T.MeshStandardMaterial({color:0x5aa9e6,transparent:true,opacity:.6,roughness:.2}));tri.position.set(-19,.05,4);tri.rotation.y=.35;scene.add(tri);
  // bút chì nằm
  var pc=new T.Group();var pb=mesh(new T.CylinderGeometry(.16,.16,6,6),mat(0xf2c230));pc.add(pb);var pt=mesh(new T.ConeGeometry(.16,.6,6),mat(0xe8c99a));pt.position.y=3.3;pc.add(pt);
  pc.rotation.z=Math.PI/2;pc.rotation.y=.6;pc.position.set(-15,.17,9.5);scene.add(pc);
}
function smallBook(col,w,h,d){
  var g=new T.Group(),cm=mat(col),pm=mat(0xf3ead6);
  var b1=mesh(new T.BoxGeometry(w,.1,d),cm);b1.position.y=.05;g.add(b1);
  var b2=mesh(new T.BoxGeometry(w,.1,d),cm);b2.position.y=h-.05;g.add(b2);
  var sp=mesh(new T.BoxGeometry(.1,h,d),cm);sp.position.set(-w/2+.05,h/2,0);g.add(sp);
  var pg=mesh(new T.BoxGeometry(w-.2,h-.2,d-.2),pm);pg.position.set(.05,h/2,0);g.add(pg);
  return g;
}

/* ---------------- Cuốn sách ---------------- */
function buildBook(scene){
  var B={};B.g=new T.Group();scene.add(B.g);
  var cover=coverTexture();cover.wrapS=cover.wrapT=T.RepeatWrapping;cover.repeat.set(-1,-1);
  var cc=0x1a437a,inner=0xe9dcc0,edge=edgeTexture();
  var em=new T.MeshStandardMaterial({map:edge,roughness:.9});
  B.paperR=new T.MeshStandardMaterial({roughness:.92});B.paperL=new T.MeshStandardMaterial({roughness:.92});
  B.setPaper=function(pno){
    if(B.paperR.map)B.paperR.map.dispose();
    B.paperR.map=tex(paperCanvas('R',pno));B.paperR.needsUpdate=true;
    if(!B.paperL.map){B.paperL.map=tex(paperCanvas('L',0));B.paperL.needsUpdate=true;}
  };
  // bìa sau + khối trang phải
  var bw=W+OVER, bd=H+2*OVER;
  var rb=mesh(new T.BoxGeometry(bw,BOARD,bd),mat(cc));rb.position.set(bw/2,BOARD/2,0);B.g.add(rb);
  var rp=mesh(new T.BoxGeometry(W,TH,H),[em,em,B.paperR,em,em,em]);rp.position.set(W/2,BOARD+TH/2,0);B.g.add(rp);B.rightPages=rp;
  // nửa trái quay quanh gáy
  B.left=new T.Group();B.left.position.set(0,TOP,0);B.g.add(B.left);
  var lp=mesh(new T.BoxGeometry(W,TH,H),[em,em,B.paperL,em,em,em]);lp.position.set(-W/2,-TH/2,0);B.left.add(lp);
  var lb=mesh(new T.BoxGeometry(bw,BOARD,bd),[mat(cc),mat(cc),mat(inner),new T.MeshStandardMaterial({map:cover,roughness:.55}),mat(cc),mat(cc)]);
  lb.position.set(-bw/2,-TH-BOARD/2,0);B.left.add(lb);
  // gáy sách (chỉ thấy khi gập)
  B.spine=mesh(new T.BoxGeometry(BOARD,2*TOP,bd),mat(0x163a69));B.spine.position.set(-BOARD/2,TOP,0);B.g.add(B.spine);
  // dải ruy-băng đánh dấu trang
  var rm=mat(0xc23b32,{roughness:.6});
  B.ribbon=new T.Group();B.g.add(B.ribbon);
  var r1=mesh(new T.BoxGeometry(.35,.02,2.2),rm);r1.position.set(.5,TOP+.012,H/2-1.0);B.ribbon.add(r1);
  var r2=mesh(new T.BoxGeometry(.35,TOP,.02),rm);r2.position.set(.5,TOP/2,H/2+.1);B.ribbon.add(r2);
  var r3=mesh(new T.BoxGeometry(.35,.02,2.6),rm);r3.position.set(.6,.012,H/2+1.4);r3.rotation.y=-.1;B.ribbon.add(r3);
  // khay (bảng) đặt mô hình trên trang phải
  var pl=mesh(new T.BoxGeometry(PLATE.w,.06,PLATE.d),mat(0x3b4352,{roughness:.55}));pl.position.set(PLATE.x,TOP+.03,PLATE.z);B.g.add(pl);B.plate=pl;
  [[-1,-1],[1,-1],[-1,1],[1,1]].forEach(function(s){var sc=mesh(new T.CylinderGeometry(.08,.08,.03,12),mat(0xaab2c0,{metalness:.6,roughness:.3}));sc.position.set(s[0]*(PLATE.w/2-.25),.045,s[1]*(PLATE.d/2-.25));pl.add(sc);});
  // trang đang lật
  var N=30,geo=new T.BufferGeometry(),pos=new Float32Array((N+1)*2*3),uv=new Float32Array((N+1)*2*2),idx=[];
  for(var i=0;i<=N;i++){for(var j=0;j<2;j++){var k=i*2+j;uv[k*2]=i/N;uv[k*2+1]=j;}if(i<N){var a=i*2;idx.push(a,a+2,a+1,a+1,a+2,a+3);}}
  geo.setAttribute('position',new T.BufferAttribute(pos,3));geo.setAttribute('uv',new T.BufferAttribute(uv,2));geo.setIndex(idx);
  var fm=new T.MeshStandardMaterial({color:0xf7eedb,emissive:0x40362a,roughness:.92,side:T.DoubleSide});
  B.flip=mesh(geo,fm);B.flip.visible=false;B.g.add(B.flip);
  B.setFlip=function(A,bend){var x=0,y=0,du=W/N;for(var i=0;i<=N;i++){for(var j=0;j<2;j++){var k=(i*2+j)*3;pos[k]=x;pos[k+1]=TOP+.02+y;pos[k+2]=j?-H/2:H/2;}var ph=A+bend*(i/N);x+=Math.cos(ph)*du;y+=Math.sin(ph)*du;}geo.attributes.position.needsUpdate=true;geo.computeVertexNormals();geo.computeBoundingSphere();};
  B.setOpen=function(u){B.left.rotation.z=-Math.PI*(1-u);B.spine.visible=u<.08;B.plate.visible=u>.97;};
  return B;
}

/* ---------------- Giao diện HTML ---------------- */
function ui(){
  var el=document.createElement('div');el.id='bk';
  el.innerHTML='<div class="bk-stage"><canvas class="bk-gl"></canvas><div class="bk-css"></div>'
   +'<div class="bk-hud"></div></div>'
   +'<a class="bk-pill bk-back" href="#/">← Trang chính</a>'
   +'<a class="bk-pill bk-les" href="#/">🎬 Video &amp; 100 câu luyện tập</a>'
   +'<button class="bk-pill bk-set" title="Tùy chỉnh giao diện">⚙</button>'
   +'<div class="bk-coverbar"><div class="bk-tip">Sách 3D Toán 9 · nhấn để mở sách · giữ chuột phải và kéo để di chuyển khung cảnh</div><button class="bk-open">Mở sách</button></div>'
   +'<div class="bk-split"><div class="bk-sp-head"></div><div class="bk-sp-tools"></div><div class="bk-sp-body"></div></div>'
   +'<div class="bk-bars"><div class="bk-ctl"><span class="bk-own"></span><span class="bk-mctl"></span></div>'
   +'<nav class="bk-nav"><button data-a="toc" title="Mục lục">☰</button><button data-a="prev" title="Bài trước">‹</button><span class="bk-cur"></span><button data-a="next" title="Bài sau">›</button><i></i>'
   +'<button data-m="book" title="Xem cả cuốn sách">📖</button><button data-m="zoom" title="Xem gần mô hình">🔍</button><button data-m="split" title="Chia đôi: mô hình ở trên, nội dung ở dưới">⬒</button><i></i><button data-a="graph" title="Hiện/ẩn đồ thị">📈</button></nav></div>'
   +'<div class="bk-graph"></div>'
   +'<div class="bk-toc"><div class="bk-toc-h"><b>Mục lục</b><button data-a="tocx">✕</button></div><div class="bk-toc-b"></div></div>';
  document.body.appendChild(el);return el;
}

function open(id){
  if(S){ if(id&&S.lessons[S.idx].id!==id){var k=S.find(id);if(k>=0)S.go(k);} return; }
  if(!T||!window.T8M||!T8M.glOK()){
    var app=document.getElementById('app');app.innerHTML='<h1>Sách 3D</h1><div class="warn">Máy hoặc trình duyệt này chưa bật được đồ họa 3D (WebGL), nên chưa mở được Sách 3D. Các bài học vẫn dùng bình thường.</div><p><a href="#/">Về mục lục</a></p>';return;}
  document.body.classList.add('bk-on');
  var el=ui(),cv=el.querySelector('.bk-gl'),cssBox=el.querySelector('.bk-css');
  var R=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});
  var LOW=window.T8SET&&T8SET.get('q3d')==='low';R.setPixelRatio(LOW?1:Math.min(window.devicePixelRatio||1,2));R.shadowMap.enabled=!LOW;R.shadowMap.type=T.PCFSoftShadowMap;
  var css=new T.CSS3DRenderer();cssBox.appendChild(css.domElement);css.domElement.style.pointerEvents='none';
  var scene=new T.Scene();scene.background=new T.Color(0x8a6343);scene.fog=new T.Fog(0x8a6343,70,140);
  var cam=new T.PerspectiveCamera(36,1,.1,400);
  scene.add(new T.HemisphereLight(0xfff3df,0x7a5a3a,1.25));
  var sun=new T.DirectionalLight(0xfff0d8,2.1);sun.position.set(-16,34,-12);sun.castShadow=true;
  sun.shadow.mapSize.set(2048,2048);var sc=sun.shadow.camera;sc.left=-28;sc.right=28;sc.top=22;sc.bottom=-22;sc.near=1;sc.far=90;sun.shadow.bias=-.0004;sun.shadow.normalBias=.03;
  scene.add(sun);var fill=new T.DirectionalLight(0xdfe8ff,.45);fill.position.set(14,18,20);scene.add(fill);
  buildDesk(scene);
  var B=buildBook(scene);
  var ctrl=new T.OrbitControls(cam,cv);ctrl.enableDamping=true;ctrl.dampingFactor=.08;
  ctrl.screenSpacePanning=true;
  // Giữ chuột phải (hoặc chuột giữa) và kéo ở bất kì đâu trong khung để di chuyển khung cảnh, kể cả khi con trỏ nằm trên trang sách.
  var pan=null;
  el.addEventListener('contextmenu',function(e){if(!e.target.closest('input,textarea'))e.preventDefault();});
  el.addEventListener('pointerdown',function(e){
    if(e.button!==2&&e.button!==1)return;
    if(!e.target.closest('.bk-stage'))return;
    e.preventDefault();e.stopPropagation();
    if(tw)return;
    pan={x:e.clientX,y:e.clientY,id:e.pointerId};el.classList.add('bk-panning');
  },true);
  function panMove(e){if(!pan)return;var dx=e.clientX-pan.x,dy=e.clientY-pan.y;pan.x=e.clientX;pan.y=e.clientY;
    var dist=cam.position.distanceTo(ctrl.target),s=2*dist*Math.tan(cam.fov*Math.PI/360)/Math.max(1,cv.clientHeight);
    var rx=new T.Vector3(),uy=new T.Vector3();cam.matrix.extractBasis(rx,uy,new T.Vector3());
    var off=rx.multiplyScalar(-dx*s).add(uy.multiplyScalar(dy*s));
    var nt=ctrl.target.clone().add(off);nt.x=Math.max(-25,Math.min(25,nt.x));nt.y=Math.max(-3,Math.min(12,nt.y));nt.z=Math.max(-20,Math.min(20,nt.z));
    off.copy(nt).sub(ctrl.target);cam.position.add(off);ctrl.target.add(off);ctrl.update();}
  function panEnd(){if(pan){pan=null;el.classList.remove('bk-panning');}}
  window.addEventListener('pointermove',panMove);window.addEventListener('pointerup',panEnd);window.addEventListener('blur',panEnd);

  var lessons=D.lessons.slice();
  S={lessons:lessons,idx:0,mode:'cover',el:el};
  S.find=function(id){for(var i=0;i<lessons.length;i++)if(lessons[i].id===id)return i;return -1;};

  // trang trái (HTML) và chú thích hình (HTML) đặt phẳng trên trang sách
  var pageEl=document.createElement('div');pageEl.className='bk-page';pageEl.style.width=(W*PX)+'px';pageEl.style.height=(H*PX)+'px';
  var pageObj=new T.CSS3DObject(pageEl);pageObj.position.set(-W/2,TOP+.004,0);pageObj.rotation.x=-Math.PI/2;pageObj.scale.setScalar(1/PX);scene.add(pageObj);
  var capEl=document.createElement('div');capEl.className='bk-cap';capEl.style.width=((W-1.0)*PX)+'px';capEl.style.height=(CAP.h*PX)+'px';
  capEl.innerHTML='<div class="bk-fig"></div><div class="bk-hint"></div><div class="bk-info"></div>';
  var capObj=new T.CSS3DObject(capEl);capObj.position.set(W/2,TOP+.004,CAP.z);capObj.rotation.x=-Math.PI/2;capObj.scale.setScalar(1/PX);scene.add(capObj);
  var infoEl=capEl.querySelector('.bk-info'),hintEl=capEl.querySelector('.bk-hint'),figEl=capEl.querySelector('.bk-fig');
  var hud=el.querySelector('.bk-hud'),ctlBar=el.querySelector('.bk-ctl'),mctl=el.querySelector('.bk-mctl'),own=el.querySelector('.bk-own');
  var spHead=el.querySelector('.bk-sp-head'),spTools=el.querySelector('.bk-sp-tools'),spBody=el.querySelector('.bk-sp-body'),bars=el.querySelector('.bk-bars');

  // sân khấu mô hình: stage (vị trí, tỉ lệ, xoay) > root (căn giữa)
  var stage=new T.Group();stage.position.set(PLATE.x,TOP+.065,PLATE.z);scene.add(stage);
  var root=new T.Group();stage.add(root);
  var ctx=null,spin=false,fitScale=.6,pop=null;
  var graphEl=el.querySelector('.bk-graph'),graph=window.T8GRAPH?T8GRAPH.create(graphEl):null,gT=0;
  var gOff=null;try{gOff=localStorage.getItem(LS+'graph');}catch(e){}
  if(gOff===null)gOff=window.innerWidth<900?'1':'0';
  var GW=370;
  function gShown(){return gOff!=='1'&&(S.mode==='book'||S.mode==='zoom')&&(cv.clientWidth||0)>=1000;}
  function applyGraph(){el.classList.toggle('g-off',gOff==='1'&&S.mode!=='split');var b=el.querySelector('[data-a="graph"]');if(b)b.classList.toggle('on',gOff!=='1');el.classList.toggle('g-side',gShown());if(graph)graph.draw();}

  function ownButtons(){
    own.innerHTML='';
    var b1=document.createElement('button');b1.textContent='⟲ Đặt lại';b1.onclick=function(){if(ctx){ctx.reset();}stage.rotation.y=0;if(S.mode!=='book')toModel(.8);};own.appendChild(b1);
    var b2=document.createElement('button');b2.textContent='🔄 Xoay';b2.onclick=function(){spin=!spin;b2.classList.toggle('on',spin);};own.appendChild(b2);
  }
  ownButtons();

  function load(i){
    if(ctx){ctx.destroy();ctx=null;}
    S.idx=i;var l=lessons[i],c=chapOf(l.chap);
    if(window.T8TUTOR)T8TUTOR.attach(l.id);
    try{localStorage.setItem(LS+'last',l.id);}catch(e){}
    var pno=2*i+2,fig='Hình '+(c.n<=10?c.n:c.code)+'.'+(1+lessons.filter(function(x,j){return j<i&&x.chap===l.chap;}).length);
    B.setPaper(pno+1);
    // nội dung trang trái
    var h='<div class="bk-run"><span>'+esc(chapName(c))+'</span><span>Trang '+pno+'</span></div>';
    h+='<div class="bk-kick">'+esc(chapName(c)).toUpperCase()+'</div><h2>'+esc(l.title)+'</h2>';
    if(l.goals&&l.goals.length)h+='<p class="bk-goal">'+l.goals.map(esc).join(' ')+'</p>';
    h+='<div class="bk-th">'+l.theory.join('')+'</div>';
    if(l.examples&&l.examples.length){h+='<h3>Ví dụ</h3>';l.examples.forEach(function(e,k){h+='<div class="bk-ex"><b>Ví dụ '+(k+1)+'.</b> '+e.q+'<details><summary>Xem lời giải</summary>'+e.a+'</details></div>';});}
    if(l.mistakes&&l.mistakes.length)h+='<h3>Lưu ý – lỗi hay gặp</h3><ul class="bk-mis">'+l.mistakes.map(function(m){return '<li>'+m+'</li>';}).join('')+'</ul>';
    h+='<p class="bk-go"><a href="#/bai/'+l.id+'">'+(/^b\d+$/.test(l.id)?'🎬 Xem video và làm 100 câu luyện tập →':'✍️ Làm bài tập của mục này →')+'</a></p>';
    pageEl.innerHTML=h;pageEl.scrollTop=0;math(pageEl);
    figEl.innerHTML='<b>'+fig+'.</b> '+esc(MT[l.model]||'Mô hình 3D');
    el.querySelector('.bk-cur').innerHTML='<b>'+(c.n<=10?'Ch. '+c.code:'Ôn')+'</b> '+esc(l.title);
    el.querySelector('.bk-les').href='#/bai/'+l.id;
    spHead.innerHTML='<div class="bk-kick">'+esc(chapName(c)).toUpperCase()+'</div><h2>'+esc(l.title)+'</h2><div class="bk-fig"><b>'+fig+'.</b> '+esc(MT[l.model]||'')+'</div>';
    spBody.innerHTML=pageEl.innerHTML.replace(/<div class="bk-run">[\s\S]*?<\/div><div class="bk-kick">[\s\S]*?<\/div><h2>[\s\S]*?<\/h2>/,'');
    // mô hình
    stage.rotation.y=0;stage.scale.setScalar(1);root.position.set(0,0,0);root.updateMatrixWorld(true);
    ctx=T8M.makeCtx(T8M.models[l.model],{scene:scene,root:root,cam:cam,ctrl:ctrl,R:R,el:el,canvas:cv,ctl:mctl,info:infoEl,hint:hintEl});
    if(graph){graph.reset();var rb=ctx.rebuild,c_=ctx;ctx.rebuild=function(){rb();graph.update(l.model,c_);};}
    ctx.start();
    // căn giữa và thu nhỏ cho vừa khay
    stage.updateMatrixWorld(true);var bb=new T.Box3().setFromObject(root),inv=root.matrixWorld.clone().invert();bb.applyMatrix4(inv);
    var sz=bb.getSize(v3()),ce=bb.getCenter(v3());
    fitScale=Math.min(1,(PLATE.w-.6)/Math.max(1,sz.x),(PLATE.d-.6)/Math.max(1,sz.z),3.6/Math.max(1,sz.y));
    root.position.set(-ce.x,0,-ce.z);
    stage.scale.setScalar(.001);pop={t:0};
    if(S.mode==='split')layoutSplit();
    var tocB=el.querySelector('.bk-toc-b');tocB.querySelectorAll('button').forEach(function(b){b.classList.toggle('on',+b.dataset.i===i);});
    if(location.hash!=='#/sach/'+l.id){try{history.replaceState(null,'','#/sach/'+l.id);}catch(e){}}
  }

  // ----- camera -----
  var tw=null;
  function tweenTo(p,t,dur){tw={p0:cam.position.clone(),t0:ctrl.target.clone(),p1:p,t1:t,k:0,d:dur||1.1};ctrl.enabled=false;}
  function fitDist(hw,hh,elev){var vf=cam.fov*Math.PI/180,hf=2*Math.atan(Math.tan(vf/2)*cam.aspect);return Math.max(hw/Math.tan(hf/2),hh/Math.tan(vf/2));}
  function bookView(){var el_=61*Math.PI/180,bh=(cv.clientHeight||600),bw_=(cv.clientWidth||800),gw=gShown()?GW:0;var extra=Math.min(.35,150/bh);var d=fitDist(11.2*bw_/(bw_-gw),7.4*(1+extra),el_);
    var hf=2*Math.atan(Math.tan(cam.fov*Math.PI/360)*cam.aspect),vis=d*Math.tan(hf/2);var t=v3(vis*gw/bw_,TOP,.35+2.6*extra);return{p:t.clone().add(v3(0,Math.sin(el_),Math.cos(el_)).multiplyScalar(d)),t:t};}
  function coverView(){var t=v3(W/2+.2,TOP*2,.6),dir=v3(.18,.86,.48).normalize();var d=fitDist(7.6,8.6);return{p:t.clone().add(dir.multiplyScalar(d)),t:t};}
  function modelView(){if(!ctx)return bookView();stage.updateMatrixWorld(true);var s=stage.scale.x;stage.scale.setScalar(fitScale);stage.updateMatrixWorld(true);
    var p=root.localToWorld(ctx.home.p.clone()),t=root.localToWorld(ctx.home.t.clone());stage.scale.setScalar(s);stage.updateMatrixWorld(true);
    var dir=p.clone().sub(t),k=Math.tan(22.5*Math.PI/180)/Math.tan(cam.fov/2*Math.PI/180);if(cam.aspect<1)k*=1/Math.max(.62,cam.aspect);
    return{p:t.clone().add(dir.multiplyScalar(k*1.2)),t:t};}
  function toModel(d){var mv=modelView();tweenTo(mv.p,mv.t,d);}
  function limits(m){
    if(m==='book'||m==='cover'){ctrl.enablePan=true;ctrl.minDistance=8;ctrl.maxDistance=70;ctrl.minPolarAngle=.05;ctrl.maxPolarAngle=1.2;ctrl.minAzimuthAngle=-.9;ctrl.maxAzimuthAngle=.9;}
    else{ctrl.enablePan=true;ctrl.minDistance=1.5;ctrl.maxDistance=45;ctrl.minPolarAngle=0;ctrl.maxPolarAngle=1.52;ctrl.minAzimuthAngle=-Infinity;ctrl.maxAzimuthAngle=Infinity;}
  }

  // ----- chế độ xem -----
  function setMode(m,instant){
    S.mode=m;el.className='m-'+m;limits(m);applyGraph();
    el.querySelectorAll('[data-m]').forEach(function(b){b.classList.toggle('on',b.dataset.m===m);});
    if(m==='split'){spTools.appendChild(ctlBar);spTools.appendChild(infoEl);spTools.appendChild(graphEl);spTools.appendChild(hintEl);}
    else{el.appendChild(graphEl);bars.insertBefore(ctlBar,bars.firstChild);if(m==='zoom'){hud.appendChild(infoEl);hud.appendChild(hintEl);}else{capEl.appendChild(hintEl);capEl.appendChild(infoEl);}}
    size();
    if(m==='book'){var bv=bookView();tweenTo(bv.p,bv.t,instant?0.01:1.1);}
    else if(m==='zoom'||m==='split')toModel(instant?0.01:1.1);
    try{if(m!=='cover')localStorage.setItem(LS+'mode',m);}catch(e){}
  }
  function layoutSplit(){}

  // ----- lật trang -----
  var flip=null;
  function go(i){
    if(i<0||i>=lessons.length||i===S.idx||flip||S.mode==='cover')return;
    var fwd=i>S.idx;
    if(S.mode!=='book'){load(i);if(S.mode!=='book')toModel(.6);return;}
    pageEl.style.visibility='hidden';capEl.style.visibility='hidden';stage.visible=false;
    flip={t:0,fwd:fwd,i:i,loaded:false};B.flip.visible=true;B.setFlip(fwd?0:Math.PI,0);
    if(fwd)load(i),stage.visible=false;
  }
  S.go=go;

  // ----- mục lục -----
  (function(){var h='',cur=-1;lessons.forEach(function(l,i){if(l.chap!==cur){cur=l.chap;h+='<h4>'+esc(chapName(chapOf(cur)))+'</h4>';}h+='<button data-i="'+i+'">'+esc(l.title)+'</button>';});
    var tb=el.querySelector('.bk-toc-b');tb.innerHTML=h;tb.querySelectorAll('button').forEach(function(b){b.onclick=function(){el.querySelector('.bk-toc').classList.remove('on');if(S.mode==='cover')openBook(+b.dataset.i);else go(+b.dataset.i);};});})();

  el.querySelector('.bk-nav').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
    var a=b.dataset.a,m=b.dataset.m;
    if(a==='prev')go(S.idx-1);else if(a==='next')go(S.idx+1);
    else if(a==='toc')el.querySelector('.bk-toc').classList.toggle('on');
    else if(a==='graph'){gOff=gOff==='1'?'0':'1';try{localStorage.setItem(LS+'graph',gOff);}catch(e){}applyGraph();size();if(S.mode==='book'){var bv=bookView();tweenTo(bv.p,bv.t,.6);}}
    else if(m){if(S.mode==='cover')openBook(S.idx,m);else setMode(m);}
  });
  el.querySelector('.bk-set').onclick=function(){if(window.T8SET)T8SET.open();};
  el.querySelector('[data-a="tocx"]').onclick=function(){el.querySelector('.bk-toc').classList.remove('on');};
  el.querySelector('.bk-open').onclick=function(){openBook(S.idx);};
  function key(e){if(!S)return;if(e.target&&/INPUT|TEXTAREA|SELECT/.test(e.target.tagName))return;
    if(e.key==='ArrowRight'||e.key==='PageDown')go(S.idx+1);else if(e.key==='ArrowLeft'||e.key==='PageUp')go(S.idx-1);
    else if(e.key==='Escape')el.querySelector('.bk-toc').classList.remove('on');}
  document.addEventListener('keydown',key);

  // ----- mở bìa -----
  var opening=null;
  function preferred(){var m=null;try{m=localStorage.getItem(LS+'mode');}catch(e){}if(!m)m=(window.innerWidth<760&&window.innerHeight>window.innerWidth)?'split':'book';return m;}
  function openBook(i,m){if(S.mode!=='cover'||opening)return;if(i!==S.idx)load(i);opening={t:0,m:m||preferred()};el.className='m-opening';
    var bv=bookView();tweenTo(bv.p,bv.t,1.6);}

  // ----- kích thước -----
  function size(){var w=cv.clientWidth||800,h=cv.clientHeight||600;R.setSize(w,h,false);css.setSize(w,h);cam.aspect=w/h;if(S.mode==='zoom'&&gShown())cam.setViewOffset(w+GW,h,GW,0,w,h);else cam.clearViewOffset();cam.updateProjectionMatrix();if(S.el)el.classList.toggle('g-side',gShown());if(graph)graph.draw();}
  var ro=window.ResizeObserver?new ResizeObserver(function(){size();}):null;if(ro)ro.observe(cv);

  // ----- vòng lặp vẽ -----
  var last=performance.now();
  function frame(t){
    var dt=Math.min(.05,(t-last)/1000);last=t;
    if(tw){tw.k+=dt/tw.d;var e=ease(Math.min(1,tw.k));cam.position.lerpVectors(tw.p0,tw.p1,e);ctrl.target.lerpVectors(tw.t0,tw.t1,e);if(tw.k>=1){tw=null;ctrl.enabled=true;}}
    if(opening){opening.t+=dt/1.4;var u=ease(Math.min(1,opening.t));B.setOpen(u);if(opening.t>=1){var m=opening.m;opening=null;pop={t:0};stage.scale.setScalar(.001);setMode(m);}}
    if(flip){flip.t+=dt/.8;var k=Math.min(1,flip.t),e2=ease(k),A=flip.fwd?Math.PI*e2:Math.PI*(1-e2),bend=(flip.fwd?-1:1)*.9*Math.sin(Math.PI*k);B.setFlip(A,bend);
      if(k>=1){B.flip.visible=false;if(!flip.fwd)load(flip.i);flip=null;pageEl.style.visibility='';capEl.style.visibility='';stage.visible=true;stage.scale.setScalar(.001);pop={t:0};}}
    if(pop&&S.mode!=='cover'&&!opening){pop.t+=dt/.7;var s=fitScale*Math.max(.001,easeBack(Math.min(1,pop.t)));stage.scale.setScalar(s);if(pop.t>=1){pop=null;stage.scale.setScalar(fitScale);}}
    if(spin&&!pop)stage.rotation.y+=dt*.5;
    if(ctx)ctx.ticks.forEach(function(f){f(dt);});
    if(graph&&graph.spec&&graph.spec.t==='time'&&S.mode!=='cover'){gT+=dt;if(gT>.25){gT=0;graph.update(lessons[S.idx].model,ctx);}}
    if(!tw)ctrl.update();
    R.render(scene,cam);
    if(S.mode==='book')css.render(scene,cam);
  }
  // khởi động
  size();
  var start=id?S.find(id):-1;if(start<0){var lastId=null;try{lastId=localStorage.getItem(LS+'last');}catch(e){}start=Math.max(0,S.find(lastId));}
  load(start);
  B.setOpen(0);limits('cover');el.className='m-cover';
  var cvw=coverView();cam.position.copy(cvw.p);ctrl.target.copy(cvw.t);ctrl.update();
  R.setAnimationLoop(frame);
  if(id)setTimeout(function(){if(S&&S.mode==='cover')openBook(S.idx);},350);
  S.dispose=function(){R.setAnimationLoop(null);if(ro)ro.disconnect();document.removeEventListener('keydown',key);if(ctx)ctx.destroy();ctrl.dispose();
    scene.traverse(function(o){if(o.geometry)o.geometry.dispose();if(o.material){[].concat(o.material).forEach(function(m){if(m.map)m.map.dispose();m.dispose();});}});
    window.removeEventListener('pointermove',panMove);window.removeEventListener('pointerup',panEnd);window.removeEventListener('blur',panEnd);R.dispose();try{R.forceContextLoss();}catch(e){}el.remove();document.body.classList.remove('bk-on');};
  S.debug={graph:graph,scene:scene,cam:cam,ctrl:ctrl,B:B,stage:stage,setMode:setMode,openBook:openBook,get ctx(){return ctx;},state:function(){return{mode:S.mode,idx:S.idx,flip:!!flip,opening:!!opening,tw:!!tw,pop:!!pop};}};
}
function close(){if(S){S.dispose();S=null;}}
window.T8BOOK={open:open,close:close,get state(){return S;}};
})();
