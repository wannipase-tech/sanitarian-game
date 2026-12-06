import urllib.request
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="3D Sanitarian Mission", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

@st.cache_data
def get_3d_libs():
    h1 = "".join(["htt", "ps://", "cdn", "js.", "cloud", "flare.", "com/ajax/libs/three.js/r128/"])
    t1 = urllib.request.urlopen(h1 + "three.min.js").read().decode("utf-8")
    h2 = "".join(["htt", "ps://", "cdn.", "jsdel", "ivr.", "net/npm/three@0.128.0/examples/js/controls/"])
    t2 = urllib.request.urlopen(h2 + "OrbitControls.js").read().decode("utf-8")
    return t1, t2

three_js, orbit_js = get_3d_libs()

html_body = """
<div id="c" style="width:100%;height:740px;position:relative;background:#0f172a;color:#fff;font-family:sans-serif;overflow:hidden;border-radius:10px;">
  <div style="position:absolute;top:10px;left:10px;right:350px;background:rgba(15,23,42,.9);padding:10px 14px;border-radius:8px;border:1px solid #334155;z-index:10">
    <b style="color:#38bdf8">🔬 ภารกิจ 5 ขั้นตอนจัดการสัตว์และแมลงพาหะ (3D Simulation)</b>
    <div id="g" style="font-size:13px;margin-top:4px">👉 หมุนกล้อง (คลิกลาก) ซูมดูสัตว์พาหะ แล้ว <b>คลิกจุดเสี่ยง (ถังขยะ / กองลัง / อ่างล้างจาน)</b></div>
  </div>
  <div style="position:absolute;top:10px;right:10px;bottom:10px;width:330px;background:rgba(15,23,42,.95);padding:14px;border-radius:10px;border:1px solid #334155;overflow-y:auto;z-index:10">
    <h3 style="margin:0;color:#38bdf8">บันทึกนักสุขาภิบาล</h3>
    <div style="font-size:13px;margin:6px 0">สำเร็จ: <b id="cnt">0/3</b> | คะแนน: <b id="sc" style="color:#10b981">0</b></div>
    <hr style="border-color:#334155">
    <div id="p" style="font-size:13px;line-height:1.5">
      <b>หลัก 5 ขั้นตอน:</b><br>1.สำรวจ → 2.จำแนก → 3.สุขาภิบาล → 4.จัดการ ≥ 2 วิธี → 5.ประเมินผล<br><br>👈 คลิกที่ตัวสัตว์/แมลง หรือจุดเสี่ยงในฉาก 3 มิติ
    </div>
  </div>
</div>
"""

js_code = """
var Z={
trash:{n:"1. จุดพักขยะเปิดฝา",s:1,d:0,c:"พบเศษอาหารล้นถัง มีหนอนแมลงวันและฝูงแมลงวันหัวเขียวบินตอมจำนวนมาก",v:[["แมลงวันบ้าน/หัวเขียว (Flies)",1],["ยุงลาย (Aedes)",0]],h:"💡 สุขาภิบาล: แยกขยะเปียกใส่ถุงมัดปากให้สนิท ปิดฝาถังขยะให้มิดชิด และล้างพื้นที่ไม่ให้มีกลิ่น",sc:[["มัดปากถุงขยะและปิดฝาถังให้มิดชิด",1,"ตัดแหล่งอาหารและกลิ่นดึงดูด ฝูงแมลงวันหายไปแล้ว!"],["ฉีดสเปรย์ฆ่าแมลงโดยไม่ปิดฝาถัง",0,"ผิดหลัก! กลิ่นอาหารจะดึงดูดแมลงวันฝูงใหม่มาเพิ่ม"]],m:"ไม่ใช้เคมี: ติดมุ้งลวด/ม่านริ้ว + กับดักกาว | ใช้เคมี: เหยื่อพิษ Fly Bait ภายนอกอาคาร",e:"ตรวจนับดัชนีแมลงวัน (Fly Grill Index ≤ 10 ตัว)"},
boxes:{n:"2. กองลังกระดาษชิดผนัง",s:1,d:0,c:"พบรอยกัดแทะกล่องกระดาษ เม็ดมูลสีดำเรียวยาวหัวท้ายแหลม 1.5 ซม. และพบหนูวิ่งเข้าออก",v:[["หนูนอร์เวย์/หนูท้องขาว (Rodents)",1],["แมลงสาบ (Cockroaches)",0]],h:"💡 สุขาภิบาล: รื้อกองลังรกชิดผนัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม. และเว้นระยะห่างผนัง",sc:[["รื้อกองลัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม.",1,"ทำลายแหล่งหลบซ่อน หนูไม่มีที่ทำรังแล้ว!"],["วางยาเบื่อหนูใต้กองลังรกๆ",0,"ไม่เหมาะสม! หนูจะตายซุกส่งกลิ่นเน่าในอาคาร"]],m:"ไม่ใช้เคมี: อุดช่อง < 0.6 ซม. + กรงดัก | ใช้เคมี: เหยื่อพิษในกล่อง Bait Station",e:"ตรวจปริมาณเหยื่อที่พร่องลงและร่องรอยมูลหนูใหม่ใน 7-14 วัน"},
drain:{n:"3. ท่อระบายน้ำและอ่างล้างจาน",s:1,d:0,c:"พบคราบไขมันหนา พื้นเปียกแฉะ เม็ดมูลคล้ายพริกไทยป่น และพบแมลงสาบไต่ตามซอกท่อ",v:[["แมลงสาบ (Cockroaches)",1],["ยุงก้นปล่อง (Anopheles)",0]],h:"💡 สุขาภิบาล: ล้างคราบไขมัน ซ่อมท่อน้ำรั่ว เช็ดพื้นครัวให้แห้งสนิท และอุดรอยแตก",sc:[["ล้างคราบไขมัน ซ่อมน้ำรั่ว และเช็ดพื้นให้แห้ง",1,"ตัดแหล่งน้ำและคราบไขมัน แมลงสาบหายไปแล้ว!"],["ฉีดสเปรย์ทับคราบไขมันหนาๆ",0,"ไม่ยั่งยืน! คราบไขมันทำให้สารเคมีเสื่อมฤทธิ์เร็ว"]],m:"ไม่ใช้เคมี: ฝาท่อกันแมลง + กับดักกาว | ใช้เคมี: หยอดเจลกำจัดแมลงสาบตามซอกมุม",e:"วางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 7 วัน"}
};
var cur=null,sc=0,cnt=0;
var c=document.getElementById("c"),sn=new THREE.Scene();sn.background=new THREE.Color(0x0f172a);
var cm=new THREE.PerspectiveCamera(45,c.clientWidth/c.clientHeight,0.1,100);cm.position.set(7.5,6.8,8.5);
var rn=new THREE.WebGLRenderer({antialias:true});rn.setSize(c.clientWidth,c.clientHeight);rn.shadowMap.enabled=true;c.appendChild(rn.domElement);
var ct=new THREE.OrbitControls(cm,rn.domElement);ct.maxPolarAngle=Math.PI/2-0.05;
sn.add(new THREE.AmbientLight(0xffffff,0.65));var dl=new THREE.DirectionalLight(0xffffff,0.85);dl.position.set(6,11,6);dl.castShadow=true;sn.add(dl);

// พื้นและผนังห้องครัว
var fl=new THREE.Mesh(new THREE.PlaneGeometry(10,10),new THREE.MeshStandardMaterial({color:0x334155,roughness:0.8}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;sn.add(fl);
sn.add(new THREE.GridHelper(10,10,0x475569,0x1e293b));
var wm=new THREE.MeshStandardMaterial({color:0x1e293b});
var w1=new THREE.Mesh(new THREE.BoxGeometry(10,3.2,0.2),wm);w1.position.set(0,1.6,-5);sn.add(w1);
var w2=new THREE.Mesh(new THREE.BoxGeometry(0.2,3.2,10),wm);w2.position.set(-5,1.6,0);sn.add(w2);

var ob=[];
function addObj(mesh,id){mesh.userData={id:id};mesh.castShadow=true;sn.add(mesh);ob.push(mesh);}

// 1. ถังขยะ + เศษขยะ + ฝูงแมลงวันบินวน
var bin=new THREE.Mesh(new THREE.CylinderGeometry(0.65,0.55,1.4,16),new THREE.MeshStandardMaterial({color:0xef4444}));bin.position.set(-3.2,0.7,2.2);addObj(bin,"trash");
var lid=new THREE.Mesh(new THREE.CylinderGeometry(0.68,0.68,0.12,16),new THREE.MeshStandardMaterial({color:0xb91c1c}));lid.position.set(-2.7,1.45,2.2);lid.rotation.z=-0.5;addObj(lid,"trash");
var flies=[];
for(var i=0;i<8;i++){
  var fg=new THREE.Group();
  var fb=new THREE.Mesh(new THREE.SphereGeometry(0.06,8,8),new THREE.MeshStandardMaterial({color:0x10b981,metalness:0.6}));
  var fw=new THREE.Mesh(new THREE.PlaneGeometry(0.18,0.06),new THREE.MeshBasicMaterial({color:0xffffff,side:THREE.DoubleSide,transparent:true,opacity:0.7}));
  fg.add(fb,fw);fg.position.set(-3.2,1.8,2.2);addObj(fg,"trash");
  flies.push({m:fg,a:i*0.8,r:0.4+Math.random()*0.4,y:1.6+Math.random()*0.5});
}

// 2. กองลังกระดาษ + ชั้นวาง + หนูวิ่งไปมา + มูลหนู
var b1=new THREE.Mesh(new THREE.BoxGeometry(1.2,0.9,1.2),new THREE.MeshStandardMaterial({color:0xd97706}));b1.position.set(-3.6,0.45,-3.4);addObj(b1,"boxes");
var b2=new THREE.Mesh(new THREE.BoxGeometry(0.9,0.8,0.9),new THREE.MeshStandardMaterial({color:0xb45309}));b2.position.set(-3.5,1.3,-3.5);b2.rotation.y=0.3;addObj(b2,"boxes");
var rats=[];
for(var j=0;j<2;j++){
  var rg=new THREE.Group();
  var rb=new THREE.Mesh(new THREE.SphereGeometry(0.18,10,10),new THREE.MeshStandardMaterial({color:0x64748b}));rb.scale.set(1.6,0.8,0.9);
  var rh=new THREE.Mesh(new THREE.ConeGeometry(0.12,0.25,8),new THREE.MeshStandardMaterial({color:0x64748b}));rh.rotation.z=-Math.PI/2;rh.position.x=0.3;
  var rt=new THREE.Mesh(new THREE.CylinderGeometry(0.02,0.01,0.45,6),new THREE.MeshStandardMaterial({color:0xfda4af}));rt.rotation.z=Math.PI/2;rt.position.x=-0.42;
  rg.add(rb,rh,rt);rg.position.set(-2.5,0.15,-2.8+j*0.8);addObj(rg,"boxes");
  rats.push({m:rg,t:j*3,bx:-2.6,bz:-2.8+j*0.7});
}

// 3. อ่างล้างจาน + ก๊อกน้ำ + น้ำขัง + แมลงสาบไต่
var sk=new THREE.Mesh(new THREE.BoxGeometry(2.6,1.1,1.2),new THREE.MeshStandardMaterial({color:0x94a3b8,metalness:0.4}));sk.position.set(2.2,0.55,-3.8);addObj(sk,"drain");
var tap=new THREE.Mesh(new THREE.CylinderGeometry(0.05,0.05,0.5,8),new THREE.MeshStandardMaterial({color:0xe2e8f0}));tap.position.set(2.2,1.3,-4.1);addObj(tap,"drain");
var pd=new THREE.Mesh(new THREE.CircleGeometry(1.15,24),new THREE.MeshStandardMaterial({color:0x0284c7,transparent:true,opacity:0.75}));pd.rotation.x=-Math.PI/2;pd.position.set(2.2,0.02,-2.5);addObj(pd,"drain");
var roaches=[];
for(var k=0;k<5;k++){
  var cg=new THREE.Group();
  var cb=new THREE.Mesh(new THREE.SphereGeometry(0.11,8,8),new THREE.MeshStandardMaterial({color:0x78350f,roughness:0.3}));cb.scale.set(1.6,0.5,1);
  cg.add(cb);cg.position.set(1.5+k*0.35,0.06,-2.5);addObj(cg,"drain");
  roaches.push({m:cg,t:k*1.3,cx:2.2,cz:-2.5});
}

var ry=new THREE.Raycaster(),ms=new THREE.Vector2();
rn.domElement.addEventListener("pointerdown",function(e){
  var r=rn.domElement.getBoundingClientRect();
  ms.x=((e.clientX-r.left)/r.width)*2-1;ms.y=-((e.clientY-r.top)/r.height)*2+1;
  ry.setFromCamera(ms,cm);var h=ry.intersectObjects(ob,true);
  if(h.length){var o=h[0].object;while(o&&!o.userData.id)o=o.parent;if(o){cur=o.userData.id;ui();}}
});

window.ui=function(){
var z=Z[cur],p=document.getElementById("p"),g=document.getElementById("g");
var bx="background:#1e293b;padding:9px;border-radius:6px;margin:6px 0;border-left:3px solid #38bdf8;";
var bt="width:100%;text-align:left;padding:8px;margin:4px 0;background:#1e293b;color:#fff;border:1px solid #475569;border-radius:6px;cursor:pointer;";
var pr="width:100%;padding:9px;margin:6px 0;background:#10b981;color:#064e3b;font-weight:bold;border:none;border-radius:6px;cursor:pointer;";
if(z.d){p.innerHTML='<div style="'+bx+'">✅ <b>'+z.n+'</b> จัดการครบ 5 ขั้นตอนแล้ว</div>';return;}
var h='<b style="color:#fbbf24">📍 '+z.n+' (ขั้น '+z.s+'/5)</b>';
if(z.s==1){g.innerHTML="👉 ขั้น 1 (สำรวจ): อ่านหลักฐานแล้วกดไปขั้น 2";h+='<div style="'+bx+'">🔍 '+z.c+'</div><button style="'+pr+'" onclick="nx(10)">ไปขั้น 2 (จำแนกชนิด) ➡️</button>';}
else if(z.s==2){g.innerHTML="👉 ขั้น 2 (จำแนกชนิด): ระบุพาหะนำโรค";z.v.forEach(function(x,i){h+='<button style="'+bt+'" onclick="cv('+i+')">🦠 '+x[0]+'</button>';});}
else if(z.s==3){g.innerHTML="👉 ขั้น 3 (สุขาภิบาล): อ่านคำแนะนำแล้วเลือกวิธีแก้ไข";h+='<div style="'+bx+';color:#a7f3d0">'+z.h+'</div>';z.sc.forEach(function(x,i){h+='<button style="'+bt+'" onclick="cs('+i+')">🧹 '+x[0]+'</button>';});}
else if(z.s==4){g.innerHTML="👉 ขั้น 4 (จัดการ ≥ 2 วิธี): ยืนยันมาตรการผสมผสาน";h+='<div style="'+bx+'">⚙️ '+z.m+'</div><button style="'+pr+'" onclick="nx(15)">ดำเนินการทั้ง 2 วิธี ➡️</button>';}
else if(z.s==5){g.innerHTML="👉 ขั้น 5 (ประเมินผล): ยืนยันการติดตามผล";h+='<div style="'+bx+'">📊 '+z.e+'</div><button style="'+pr+'" onclick="fn()">ยืนยันประเมินผล ✅</button>';}
p.innerHTML=h;};

