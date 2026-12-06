import urllib.request
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="3D Sanitarian Mission", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

@st.cache_data
def get_3d_libs():
    host = "".join(["htt", "ps://", "cdn", "js.", "cloud", "flare.", "com/ajax/libs/three.js/r128/"])
    t1 = urllib.request.urlopen(host + "three.min.js").read().decode("utf-8")
    host2 = "".join(["htt", "ps://", "cdn.", "jsdel", "ivr.", "net/npm/three@0.128.0/examples/js/controls/"])
    t2 = urllib.request.urlopen(host2 + "OrbitControls.js").read().decode("utf-8")
    return t1, t2

three_js, orbit_js = get_3d_libs()

html_body = """
<div id="c" style="width:100%;height:730px;position:relative;background:#0f172a;color:#fff;font-family:sans-serif;overflow:hidden;border-radius:10px;">
  <div style="position:absolute;top:10px;left:10px;right:350px;background:rgba(15,23,42,.9);padding:10px;border-radius:8px;border:1px solid #334155;z-index:10">
    <b style="color:#38bdf8">🔬 5 ขั้นตอนจัดการพาหะ (3D)</b>
    <div id="g" style="font-size:13px;margin-top:4px">👉 หมุนกล้อง (คลิกลาก) แล้ว <b>คลิกวัตถุ 3 มิติ (ถังขยะ / กองลัง / อ่างล้างจาน)</b></div>
  </div>
  <div style="position:absolute;top:10px;right:10px;bottom:10px;width:330px;background:rgba(15,23,42,.95);padding:14px;border-radius:10px;border:1px solid #334155;overflow-y:auto;z-index:10">
    <h3 style="margin:0;color:#38bdf8">บันทึกนักสุขาภิบาล</h3>
    <div style="font-size:13px;margin:6px 0">สำเร็จ: <b id="cnt">0/3</b> | คะแนน: <b id="sc" style="color:#10b981">0</b></div>
    <hr style="border-color:#334155">
    <div id="p" style="font-size:13px;line-height:1.5">
      <b>หลัก 5 ขั้นตอน:</b><br>1.สำรวจ → 2.จำแนก → 3.สุขาภิบาล → 4.จัดการ ≥ 2 วิธี → 5.ประเมินผล<br><br>👈 คลิกจุดเสี่ยงในฉาก 3 มิติ
    </div>
  </div>
</div>
"""

js_code = """
var Z={
trash:{n:"1. จุดพักขยะเปิดฝา",s:1,d:0,c:"เศษอาหารล้นถัง มีหนอนและแมลงวันตอมจำนวนมาก",v:[["แมลงวัน (Flies)",1],["ยุงลาย",0]],h:"💡 สุขาภิบาล: แยกขยะเปียกมัดปากถุงให้สนิทและปิดฝาถังขยะมิดชิด",sc:[["มัดปากถุงขยะและปิดฝาถังมิดชิด",1,"ตัดแหล่งอาหารสำเร็จ!"],["ฉีดสเปรย์โดยไม่ปิดฝาถัง",0,"ผิดหลัก! กลิ่นจะดึงดูดแมลงวันมาเพิ่ม"]],m:"ไม่ใช้เคมี: ติดมุ้งลวด/กับดักกาว | ใช้เคมี: วางเหยื่อพิษแมลงวันภายนอก",e:"ตรวจนับดัชนีแมลงวัน (Fly Grill Index ≤ 10)"},
boxes:{n:"2. กองลังชิดผนัง",s:1,d:0,c:"รอยกัดแทะกล่องกระดาษ มูลดำเรียวยาวหัวท้ายแหลม 1.5 ซม.",v:[["หนู (Rodents)",1],["แมลงสาบ",0]],h:"💡 สุขาภิบาล: รื้อกองลังรกชิดผนัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม.",sc:[["รื้อกองลัง จัดของขึ้นชั้นสูง 30 ซม.",1,"ทำลายที่หลบซ่อนสำเร็จ!"],["วางยาเบื่อใต้กองลังรกๆ",0,"ไม่เหมาะสม! หนูจะตายซุกส่งกลิ่นเน่า"]],m:"ไม่ใช้เคมี: อุดช่อง < 0.6 ซม. + กรงดัก | ใช้เคมี: เหยื่อพิษใน Bait Station",e:"ตรวจปริมาณเหยื่อและร่องรอยมูลหนูใหม่ใน 7-14 วัน"},
drain:{n:"3. ท่อน้ำและอ่างล้างจาน",s:1,d:0,c:"คราบไขมันหนา พื้นเปียกแฉะ มูลคล้ายพริกไทยป่นและคราบไข่สีน้ำตาล",v:[["แมลงสาบ (Cockroaches)",1],["ยุงก้นปล่อง",0]],h:"💡 สุขาภิบาล: ล้างคราบไขมัน ซ่อมน้ำรั่ว เช็ดพื้นแห้ง และอุดรอยแตก",sc:[["ล้างคราบไขมัน ซ่อมน้ำรั่ว เช็ดพื้นแห้ง",1,"ตัดแหล่งน้ำและไขมันสำเร็จ!"],["ฉีดสเปรย์ทับคราบไขมันหนา",0,"ไม่ยั่งยืน! ไขมันทำให้ยาเสื่อมฤทธิ์เร็ว"]],m:"ไม่ใช้เคมี: ฝาท่อกันแมลง + กับดักกาว | ใช้เคมี: หยอดเจลตามซอกมุม",e:"วางกับดักกาวสำรวจแมลงสาบหลังทำ 7 วัน"}
};
var cur=null,sc=0,cnt=0;
var c=document.getElementById("c"),sn=new THREE.Scene();sn.background=new THREE.Color(0x0f172a);
var cm=new THREE.PerspectiveCamera(45,c.clientWidth/c.clientHeight,0.1,100);cm.position.set(7,6.5,8.5);
var rn=new THREE.WebGLRenderer({antialias:true});rn.setSize(c.clientWidth,c.clientHeight);c.appendChild(rn.domElement);
var ct=new THREE.OrbitControls(cm,rn.domElement);ct.maxPolarAngle=Math.PI/2-0.05;
sn.add(new THREE.AmbientLight(0xffffff,0.7));var dl=new THREE.DirectionalLight(0xffffff,0.8);dl.position.set(5,10,5);sn.add(dl);
var fl=new THREE.Mesh(new THREE.PlaneGeometry(10,10),new THREE.MeshStandardMaterial({color:0x334155}));fl.rotation.x=-Math.PI/2;sn.add(fl);
sn.add(new THREE.GridHelper(10,10,0x475569,0x1e293b));
var ob=[];
var bin=new THREE.Mesh(new THREE.CylinderGeometry(0.65,0.55,1.4,16),new THREE.MeshStandardMaterial({color:0xef4444}));bin.position.set(-3.5,0.7,2.5);
var lid=new THREE.Mesh(new THREE.CylinderGeometry(0.68,0.68,0.12,16),new THREE.MeshStandardMaterial({color:0xb91c1c}));lid.position.set(-3,1.45,2.5);lid.rotation.z=-0.5;
sn.add(bin,lid);bin.userData={id:"trash"};lid.userData={id:"trash"};ob.push(bin,lid);
var b1=new THREE.Mesh(new THREE.BoxGeometry(1.3,1.1,1.3),new THREE.MeshStandardMaterial({color:0xd97706}));b1.position.set(-3.5,0.55,-3);
sn.add(b1);b1.userData={id:"boxes"};ob.push(b1);
var sk=new THREE.Mesh(new THREE.BoxGeometry(2.5,1.2,1.2),new THREE.MeshStandardMaterial({color:0x94a3b8}));sk.position.set(2.5,0.6,-3.5);
var pd=new THREE.Mesh(new THREE.CircleGeometry(1.1,20),new THREE.MeshStandardMaterial({color:0x0284c7}));pd.rotation.x=-Math.PI/2;pd.position.set(2.5,0.02,-2.3);
sn.add(sk,pd);sk.userData={id:"drain"};pd.userData={id:"drain"};ob.push(sk,pd);
var ry=new THREE.Raycaster(),ms=new THREE.Vector2();
rn.domElement.addEventListener("pointerdown",function(e){var r=rn.domElement.getBoundingClientRect();ms.x=((e.clientX-r.left)/r.width)*2-1;ms.y=-((e.clientY-r.top)/r.height)*2+1;ry.setFromCamera(ms,cm);var h=ry.intersectObjects(ob);if(h.length){cur=h[0].object.userData.id;ui();}});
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
window.nx=function(n){sc+=n;document.getElementById("sc").innerText=sc;Z[cur].s++;ui();};
window.cv=function(i){if(Z[cur].v[i][1]){alert("✅ ถูกต้อง!");nx(10);}else alert("❌ ลองดูหลักฐานอีกครั้ง");};
window.cs=function(i){var x=Z[cur].sc[i];if(x[1]){alert("✅ "+x[2]);if(cur=="trash"){lid.position.set(-3.5,1.45,2.5);lid.rotation.z=0;bin.material.color.setHex(0x10b981);}if(cur=="boxes"){b1.position.y=0.9;b1.material.color.setHex(0x38bdf8);}if(cur=="drain"){pd.visible=false;sk.material.color.setHex(0x10b981);}nx(15);}else alert("⚠️ "+x[2]);};
window.fn=function(){Z[cur].d=1;sc+=10;cnt++;document.getElementById("sc").innerText=sc;document.getElementById("cnt").innerText=cnt+"/3";if(cnt==3)document.getElementById("g").innerHTML="🎉 <b>ภารกิจสำเร็จครบทั้ง 3 จุด!</b>";ui();};
(function lp(){requestAnimationFrame(lp);ct.update();rn.render(sn,cm);})();
"""

open_s = "<scr" + "ipt>"
close_s = "</scr" + "ipt>"
full_html = html_body + open_s + three_js + "\n" + orbit_js + "\n" + js_code + close_s
components.html(full_html, height=750, scrolling=False)
