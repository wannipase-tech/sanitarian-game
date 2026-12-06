import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="3D Sanitarian Mission", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

game_html = """
<div id="c" style="width:100%;height:740px;position:relative;background:#0f172a;color:#fff;font-family:sans-serif;overflow:hidden;border-radius:10px;">
  <div style="position:absolute;top:10px;left:10px;right:360px;background:rgba(15,23,42,.9);border:1px solid #334155;border-radius:10px;padding:10px 15px;z-index:10;">
    <b style="color:#38bdf8;">🔬 ภารกิจ 5 ขั้นตอนจัดการพาหะนำโรค (3D)</b>
    <div id="g" style="font-size:13px;margin-top:4px;">👉 หมุนกล้อง (คลิกลาก) แล้ว <b>คลิกวัตถุในฉาก 3 มิติ (ถังขยะ / กองลัง / อ่างล้างจาน)</b> เพื่อเริ่มสำรวจ</div>
  </div>
  <div style="position:absolute;top:10px;right:10px;bottom:10px;width:340px;background:rgba(15,23,42,.95);border:1px solid #334155;border-radius:12px;padding:15px;z-index:10;overflow-y:auto;">
    <h3 style="margin:0;color:#38bdf8;">บันทึกนักสุขาภิบาล</h3>
    <div style="font-size:13px;margin:6px 0;">แก้ไขแล้ว: <b id="cnt">0/3</b> | คะแนน: <b id="sc" style="color:#10b981;">0</b></div><hr style="border-color:#334155;">
    <div id="p" style="font-size:13px;line-height:1.5;">
      <div style="background:#1e293b;border-left:4px solid #38bdf8;padding:10px;border-radius:6px;">
        <b>หลัก 5 ขั้นตอน:</b><br>1.สำรวจ → 2.จำแนกชนิด → 3.สุขาภิบาล → 4.จัดการ ≥ 2 วิธี → 5.ประเมินผล<br><br>👈 คลิกเลือกจุดเสี่ยงในฉาก 3 มิติเพื่อเริ่มงาน
      </div>
    </div>
  </div>
</div>
<script src="https://cloudflare.com"></script>
<script src="https://jsdelivr.net"></script>
<script>
const Z = {
  trash:{n:"1. จุดพักขยะเปิดฝา",s:1,done:false,clue:"พบเศษอาหารล้นถัง มีหนอนแมลงวันและแมลงวันหัวเขียวตอมจำนวนมาก",v:[["แมลงวันบ้าน/หัวเขียว (Flies)",1],["ยุงลาย (Aedes)",0]],sh:"💡 <b>สุขาภิบาล:</b> แยกขยะเปียกใส่ถุงมัดปากให้สนิท ปิดฝาถังขยะให้มิดชิด และล้างพื้นที่ไม่ให้มีกลิ่น",sc:[["คัดแยกขยะ มัดปากถุง และปิดฝาถังขยะมิดชิด",1,"ตัดแหล่งอาหารและกลิ่นดึงดูดสำเร็จ!"],["ฉีดสเปรย์ฆ่าแมลงทันทีโดยไม่ปิดฝาถัง",0,"ผิดหลัก! กลิ่นอาหารจะดึงดูดแมลงวันมาเพิ่มอีก"]],nc:"ติดมุ้งลวด/ม่านริ้วกันแมลง + กับดักกาวเหนียว",ch:"วางเหยื่อพิษกำจัดแมลงวัน (Fly Bait) ภายนอกอาคาร",ev:"ตรวจนับดัชนีแมลงวัน (Fly Grill Index) ให้ ≤ 10 ตัว"},
  boxes:{n:"2. กองลังกระดาษชิดผนัง",s:1,done:false,clue:"พบรอยกัดแทะที่กล่องกระดาษ มีมูลสีดำเรียวยาวหัวท้ายแหลม 1.5 ซม.",v:[["หนูนอร์เวย์/หนูท้องขาว (Rodents)",1],["แมลงสาบ (Cockroaches)",0]],sh:"💡 <b>สุขาภิบาล:</b> รื้อกองลังรกชิดผนัง จัดวางของบนชั้นสูงจากพื้น 15-30 ซม. และเว้นระยะห่างผนัง",sc:[["รื้อกองลัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม.",1,"ทำลายแหล่งหลบซ่อนและที่ทำรังของหนูสำเร็จ!"],["วางยาเบื่อหนูใต้กองลังรกๆ",0,"ไม่เหมาะสม! หนูจะตายซุกส่งกลิ่นเน่าในอาคาร"]],nc:"อุดช่องโหว่ประตู/ท่อให้เล็กกว่า 0.6 ซม. + กรงดัก",ch:"วางเหยื่อพิษในกล่องสถานีเหยื่อ (Bait Station)",ev:"ตรวจเช็กปริมาณเหยื่อและร่องรอยมูลหนูใหม่ใน 7-14 วัน"},
  drain:{n:"3. ท่อระบายน้ำและอ่างล้างจาน",s:1,done:false,clue:"พบคราบไขมันหนา พื้นเปียกแฉะ มีมูลคล้ายเม็ดพริกไทยป่นและคราบไข่สีน้ำตาล",v:[["แมลงสาบ (Cockroaches)",1],["ยุงก้นปล่อง (Anopheles)",0]],sh:"💡 <b>สุขาภิบาล:</b> ล้างคราบไขมัน ซ่อมท่อน้ำรั่ว เช็ดพื้นครัวให้แห้งสนิท และอุดรอยแตกผนัง",sc:[["ล้างคราบไขมัน ซ่อมจุดน้ำรั่ว และเช็ดพื้นให้แห้ง",1,"ตัดแหล่งน้ำและคราบไขมันของแมลงสาบสำเร็จ!"],["ฉีดสเปรย์ลงท่อที่มีคราบไขมันหนา",0,"ไม่ยั่งยืน! คราบไขมันทำให้สารเคมีเสื่อมฤทธิ์เร็ว"]],nc:"ติดตะแกรงกันแมลงย้อนกลับที่ท่อ + กับดักกาว",ch:"หยอดเจลกำจัดแมลงสาบตามซอกมุมอับที่ปลอดภัยจากอาหาร",ev:"วางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 7 วัน"}
};
let cur=null,score=0,doneCnt=0;
const c=document.getElementById("c"),scn=new THREE.Scene();scn.background=new THREE.Color(0x0f172a);
const cam=new THREE.PerspectiveCamera(45,c.clientWidth/c.clientHeight,0.1,100);cam.position.set(7,6.5,8.5);
const ren=new THREE.WebGLRenderer({antialias:true});ren.setSize(c.clientWidth,c.clientHeight);c.appendChild(ren.domElement);
const ctrl=new THREE.OrbitControls(cam,ren.domElement);ctrl.maxPolarAngle=Math.PI/2-0.05;
scn.add(new THREE.AmbientLight(0xffffff,0.65));const dl=new THREE.DirectionalLight(0xffffff,0.8);dl.position.set(5,10,5);scn.add(dl);
const fl=new THREE.Mesh(new THREE.PlaneGeometry(10,10),new THREE.MeshStandardMaterial({color:0x334155}));fl.rotation.x=-Math.PI/2;scn.add(fl);
scn.add(new THREE.GridHelper(10,10,0x475569,0x1e293b));
const wm=new THREE.MeshStandardMaterial({color:0x1e293b});
const w1=new THREE.Mesh(new THREE.BoxGeometry(10,3.5,0.2),wm);w1.position.set(0,1.75,-5);scn.add(w1);
const w2=new THREE.Mesh(new THREE.BoxGeometry(0.2,3.5,10),wm);w2.position.set(-5,1.75,0);scn.add(w2);
const objs=[];
const bin=new THREE.Mesh(new THREE.CylinderGeometry(0.65,0.55,1.4,16),new THREE.MeshStandardMaterial({color:0xef4444}));bin.position.set(-3.5,0.7,2.5);
const lid=new THREE.Mesh(new THREE.CylinderGeometry(0.68,0.68,0.12,16),new THREE.MeshStandardMaterial({color:0xb91c1c}));lid.position.set(-3.0,1.45,2.5);lid.rotation.z=-0.5;
scn.add(bin,lid);bin.userData={id:"trash"};lid.userData={id:"trash"};objs.push(bin,lid);
const b1=new THREE.Mesh(new THREE.BoxGeometry(1.2,0.9,1.2),new THREE.MeshStandardMaterial({color:0xd97706}));b1.position.set(-3.8,0.45,-3.5);
const b2=new THREE.Mesh(new THREE.BoxGeometry(0.9,0.8,0.9),new THREE.MeshStandardMaterial({color:0xb45309}));b2.position.set(-3.7,1.3,-3.6);b2.rotation.y=0.3;
scn.add(b1,b2);b1.userData={id:"boxes"};b2.userData={id:"boxes"};objs.push(b1,b2);
const sink=new THREE.Mesh(new THREE.BoxGeometry(2.6,1.2,1.2),new THREE.MeshStandardMaterial({color:0x94a3b8}));sink.position.set(2.5,0.6,-3.8);
const pud=new THREE.Mesh(new THREE.CircleGeometry(1.1,20),new THREE.MeshStandardMaterial({color:0x0284c7,transparent:true,opacity:0.75}));pud.rotation.x=-Math.PI/2;pud.position.set(2.5,0.02,-2.7);
scn.add(sink,pud);sink.userData={id:"drain"};pud.userData={id:"drain"};objs.push(sink,pud);
const ray=new THREE.Raycaster(),m=new THREE.Vector2();
ren.domElement.addEventListener("pointerdown",e=>{const r=ren.domElement.getBoundingClientRect();m.x=((e.clientX-r.left)/r.width)*2-1;m.y=-((e.clientY-r.top)/r.height)*2+1;ray.setFromCamera(m,cam);const h=ray.intersectObjects(objs);if(h.length>0){cur=h[0].object.userData.id;ui();}});
function ui(){
  const z=Z[cur],p=document.getElementById("p"),g=document.getElementById("g");
  const bx="background:#1e293b;border-left:4px solid #38bdf8;padding:10px;border-radius:6px;margin:8px 0;";
  const sn="background:rgba(16,185,129,.15);border:1px solid #10b981;padding:10px;border-radius:8px;margin:8px 0;color:#a7f3d0;";
  const bt="width:100%;text-align:left;padding:9px;margin:4px 0;background:#1e293b;color:#fff;border:1px solid #475569;border-radius:6px;cursor:pointer;";
  const pr="width:100%;padding:10px;margin:6px 0;background:#10b981;color:#064e3b;font-weight:bold;border:none;border-radius:6px;cursor:pointer;";
  if(z.done){p.innerHTML='<div style="'+sn+'">✅ <b>'+z.n+'</b> จัดการครบ 5 ขั้นตอนแล้ว</div>';return;}
  let h='<h4 style="color:#fbbf24;margin:4px 0;">📍 '+z.n+' (ขั้นที่ '+z.s+'/5)</h4>';
  if(z.s===1){g.innerHTML="👉 ขั้นที่ 1: อ่านหลักฐานการสำรวจ แล้วกดปุ่มไปขั้นที่ 2";h+='<div style="'+bx+'"><b>1. สำรวจ:</b><br>'+z.clue+'</div><button style="'+pr+'" onclick="nxt(10)">บันทึกผลสำรวจ → ขั้นที่ 2 ➡️</button>';}
  else if(z.s===2){g.innerHTML="👉 ขั้นที่ 2: จำแนกชนิดพาหะนำโรคจากหลักฐาน";h+='<b>2. จำแนกชนิด:</b>';z.v.forEach((x,i)=>h+='<button style="'+bt+'" onclick="chkV('+i+')">🦠 '+x[0]+'</button>');}
  else if(z.s===3){g.innerHTML="👉 ขั้นที่ 3: อ่านวิธีปรับปรุงสุขาภิบาล แล้วกดเลือกมาตรการ";h+='<div style="'+sn+'">'+z.sh+'</div><b>3. สุขาภิบาล:</b>';z.sc.forEach((x,i)=>h+='<button style="'+bt+'" onclick="chkS('+i+')">🧹 '+x[0]+'</button>');}
  else if(z.s===4){g.innerHTML="👉 ขั้นที่ 4: ยืนยันการจัดการแบบผสมผสาน ≥ 2 วิธี";h+='<div style="'+bx+'"><b>4. จัดการ ≥ 2 วิธี:</b><br>• <b>ไม่ใช้เคมี:</b> '+z.nc+'<br>• <b>ใช้เคมี:</b> '+z.ch+'</div><button style="'+pr+'" onclick="nxt(15)">ดำเนินการทั้ง 2 วิธีร่วมกัน ➡️</button>';}
  else if(z.s===5){g.innerHTML="👉 ขั้นที่ 5: ยืนยันการติดตามประเมินผล";h+='<div style="'+bx+'"><b>5. ประเมินผล:</b><br>'+z.ev+'</div><button style="'+pr+'" onclick="fin()">ยืนยันการประเมินผล ✅</button>';}
  p.innerHTML=h;
}
window.nxt=pts=>{score+=pts;document.getElementById("sc").innerText=score;Z[cur].s++;ui();};
window.chkV=i=>{if(Z[cur].v[i][1]){alert("✅ ถูกต้อง! (+10 คะแนน)");nxt(10);}else alert("❌ ยังไม่ถูกต้อง ลองอ่านคำใบ้อีกครั้ง");};
window.chkS=i=>{const x=Z[cur].sc[i];if(x[1]){alert("✅ "+x[2]+" (+15 คะแนน)");if(cur==="trash"){lid.position.set(-3.5,1.45,2.5);lid.rotation.z=0;bin.material.color.setHex(0x10b981);}else if(cur==="boxes"){b1.position.set(-3.5,0.65,-3.2);b2.position.set(-3.5,1.5,-3.2);b2.rotation.y=0;b1.material.color.setHex(0x38bdf8);}else if(cur==="drain"){pud.visible=false;sink.material.color.setHex(0x10b981);}nxt(15);}else alert("⚠️ "+x[2]);};
window.fin=()=>{Z[cur].done=true;score+=10;doneCnt++;document.getElementById("sc").innerText=score;document.getElementById("cnt").innerText=doneCnt+"/3";if(doneCnt===3){document.getElementById("g").innerHTML="🎉 <b>ภารกิจสำเร็จสมบูรณ์!</b> จัดการครบทั้ง 3 จุดตามหลัก 5 ขั้นตอนแล้ว";document.getElementById("p").innerHTML='<div style="background:rgba(16,185,129,.15);border:1px solid #10b981;padding:10px;border-radius:8px;color:#a7f3d0;"><b>🏆 เยี่ยมมาก!</b> ดำเนินการครบตามมาตรฐานอนามัยสิ่งแวดล้อม</div><button style="width:100%;padding:10px;margin-top:8px;background:#10b981;color:#064e3b;font-weight:bold;border:none;border-radius:6px;cursor:pointer;" onclick="location.reload()">🔄 เริ่มภารกิจใหม่</button>';}else{document.getElementById("g").innerHTML="👉 เหลืออีก "+(3-doneCnt)+" จุด คลิกเลือกจุดเสี่ยงถัดไปในฉาก 3 มิติ";ui();}};
function anim(){requestAnimationFrame(anim);ctrl.update();ren.render(scn,cam);}anim();
