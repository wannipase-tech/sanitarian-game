import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Sanitarian Field Simulator", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

html_code = """
<div style="width:100%;height:740px;background:#0f172a;color:#f8fafc;font-family:sans-serif;display:flex;gap:12px;padding:12px;box-sizing:border-box;">
  <div style="flex:1.6;background:#1e293b;border-radius:12px;border:1px solid #334155;overflow:hidden;display:flex;flex-direction:column;">
    <div style="padding:10px 14px;background:#0f172a;border-bottom:1px solid #334155;display:flex;justify-content:space-between;align-items:center;">
      <div><span style="background:#0284c7;padding:2px 10px;border-radius:10px;font-size:12px;font-weight:bold;">สถานที่: โรงอาหารและครัวกลาง</span>
      <div id="guide" style="font-size:13px;margin-top:4px;color:#e2e8f0;">👉 <b>คลิกที่จุดเสี่ยงในภาพห้องครัว</b> เพื่อใช้กล้องส่องขยายตรวจสอบ</div></div>
      <div style="font-size:13px;">แก้ไขแล้ว: <b id="cnt" style="color:#38bdf8;">0/3</b> | คะแนน: <b id="sc" style="color:#10b981;">0</b></div>
    </div>
    <svg viewBox="0 0 800 500" style="width:100%;height:100%;background:linear-gradient(#334155 60%, #1e293b 60%);">
      <rect x="40" y="25" width="720" height="260" fill="#475569" rx="6"/>
      <rect x="70" y="50" width="150" height="100" fill="#bae6fd" stroke="#94a3b8" stroke-width="5"/>
      <line x1="145" y1="50" x2="145" y2="150" stroke="#94a3b8" stroke-width="3"/>
      <text x="400" y="48" fill="#cbd5e1" font-size="14" text-anchor="middle" font-weight="bold">พื้นที่เตรียมอาหารและล้างทำความสะอาด (คลิกจุดเสี่ยงเพื่อส่องขยาย)</text>
      <g id="obj-boxes" style="cursor:pointer;" onclick="openZone('boxes')">
        <rect x="65" y="230" width="110" height="85" fill="#d97706" stroke="#92400e" stroke-width="3"/>
        <rect x="85" y="165" width="85" height="65" fill="#f59e0b" stroke="#92400e" stroke-width="3"/>
        <g id="rat-art" transform="translate(185,295)"><ellipse cx="0" cy="0" rx="22" ry="11" fill="#64748b"/><circle cx="18" cy="-3" r="8" fill="#64748b"/><path d="M-22 0 Q-45 -10 -55 5" stroke="#fda4af" stroke-width="3" fill="none"/></g>
        <rect x="60" y="125" width="150" height="24" rx="12" fill="#dc2626"/><text x="135" y="141" fill="#fff" font-size="12" text-anchor="middle" font-weight="bold">❗ 1. กองลังชิดผนัง</text>
      </g>
      <g id="obj-drain" style="cursor:pointer;" onclick="openZone('drain')">
        <rect x="300" y="200" width="210" height="110" fill="#94a3b8" stroke="#64748b" stroke-width="3"/>
        <path d="M405 200 L405 165 Q405 150 420 150" stroke="#e2e8f0" stroke-width="6" fill="none"/>
        <ellipse id="puddle-art" cx="405" cy="335" rx="95" ry="22" fill="#0284c7" opacity="0.75"/>
        <g id="roach-art" transform="translate(380,332)"><ellipse cx="0" cy="0" rx="14" ry="7" fill="#78350f"/><path d="M12 -3 Q24 -12 30 -10 M12 3 Q24 12 30 10" stroke="#78350f" stroke-width="1.5" fill="none"/></g>
        <rect x="320" y="115" width="170" height="24" rx="12" fill="#dc2626"/><text x="405" y="131" fill="#fff" font-size="12" text-anchor="middle" font-weight="bold">❗ 2. อ่างล้างจาน/ท่อน้ำ</text>
      </g>
      <g id="obj-trash" style="cursor:pointer;" onclick="openZone('trash')">
        <polygon points="610,210 700,210 690,320 620,320" fill="#ef4444" stroke="#991b1b" stroke-width="3"/>
        <ellipse cx="655" cy="210" rx="45" ry="12" fill="#facc15"/>
        <rect id="lid-art" x="685" y="175" width="75" height="12" rx="5" fill="#b91c1c" transform="rotate(35 685 175)"/>
        <g id="flies-art" fill="#0f172a"><circle cx="635" cy="180" r="4"/><circle cx="660" cy="165" r="4"/><circle cx="680" cy="185" r="4"/></g>
        <rect x="580" y="115" width="150" height="24" rx="12" fill="#dc2626"/><text x="655" y="131" fill="#fff" font-size="12" text-anchor="middle" font-weight="bold">❗ 3. ถังขยะเปิดฝา</text>
      </g>
    </svg>
  </div>
  <div style="flex:1;background:#1e293b;border-radius:12px;border:1px solid #334155;padding:15px;overflow-y:auto;">
    <h3 style="margin:0 0 8px 0;color:#38bdf8;">🔬 กล้องส่องขยาย & บันทึก 5 ขั้นตอน</h3>
    <div id="panel" style="font-size:13.5px;line-height:1.5;">
      <div style="background:#0f172a;padding:12px;border-radius:8px;border-left:4px solid #38bdf8;">
        <b>หลัก 5 ขั้นตอนจัดการพาหะ:</b><br>1️⃣ <b>สำรวจ:</b> ส่องขยายดูร่องรอยจริง<br>2️⃣ <b>จำแนกชนิด:</b> ระบุชนิดพาหะ<br>3️⃣ <b>สุขาภิบาล:</b> ตัดอาหาร น้ำ ที่หลบซ่อน<br>4️⃣ <b>จัดการ ≥ 2 วิธี:</b> ไม่ใช้เคมี + ใช้เคมี<br>5️⃣ <b>ประเมินผล:</b> ติดตามผลหลังทำ
      </div>
      <p style="color:#fbbf24;margin-top:12px;">👈 คลิกที่ป้ายสีแดงในภาพห้องครัวด้านซ้ายเพื่อเริ่มตรวจสอบ</p>
    </div>
  </div>
</div>
"""

js_code = """
var DATA = {
  boxes: {
    title: "จุดที่ 1: กองลังกระดาษชิดผนัง", step: 1, done: false,
    zoom: '<svg viewBox="0 0 260 95" style="width:100%;background:#0f172a;border-radius:8px;border:1px solid #475569;"><rect x="15" y="15" width="90" height="70" fill="#d97706"/><ellipse cx="155" cy="65" rx="26" ry="13" fill="#64748b"/><circle cx="176" cy="60" r="9" fill="#64748b"/><ellipse cx="135" cy="85" rx="6" ry="2.5" fill="#000"/><text x="125" y="22" fill="#fbbf24" font-size="11">🔍 ภาพขยาย: รอยแทะลัง + มูลหัวท้ายแหลม 1.5 ซม.</text></svg>',
    clue: "พบรอยกัดแทะมุมกล่องกระดาษ เม็ดมูลสีดำเรียวยาวหัวท้ายแหลมขนาด 1.5 ซม. และพบหนูอาศัยตามซอก",
    vec: [["หนูนอร์เวย์ / หนูท้องขาว (Rodents)", 1], ["แมลงสาบเยอรมัน (Cockroaches)", 0]],
    sanTip: "💡 <b>สุขาภิบาล (ทำลายที่หลบซ่อน):</b> รื้อกองลังกระดาษรกชิดผนัง จัดวางของบนชั้นสูงจากพื้น 15-30 ซม.",
    sanOpt: [["รื้อกองลัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม. ห่างผนัง", 1, "ทำลายแหล่งหลบซ่อน หนูไม่มีที่ทำรังแล้ว!"], ["วางยาเบื่อหนูไว้ใต้กองลังรกๆ", 0, "ผิดหลัก! หนูจะตายซุกใต้กองลังส่งกลิ่นเน่า"]],
    ctrl: "1) ไม่ใช้สารเคมี: อุดช่องโหว่ < 0.6 ซม. + กรงดักหนู<br>2) ใช้สารเคมี: เหยื่อพิษในกล่อง Bait Station",
    eval: "ตรวจเช็กปริมาณเหยื่อที่ถูกกินและสำรวจมูลหนูใหม่ใน 7-14 วัน"
  },
  drain: {
    title: "จุดที่ 2: อ่างล้างจานและท่อระบายน้ำ", step: 1, done: false,
    zoom: '<svg viewBox="0 0 260 95" style="width:100%;background:#0f172a;border-radius:8px;border:1px solid #475569;"><ellipse cx="130" cy="60" rx="85" ry="22" fill="#0284c7" opacity="0.6"/><ellipse cx="110" cy="58" rx="20" ry="10" fill="#78350f"/><rect x="165" y="65" width="14" height="8" rx="3" fill="#451a03"/><text x="125" y="22" fill="#fbbf24" font-size="11">🔍 ภาพขยาย: คราบไขมัน + แมลงสาบ + ปลอกไข่ (Ootheca)</text></svg>',
    clue: "พบคราบไขมันหนา พื้นเปียกแฉะ เม็ดมูลเล็กคล้ายเม็ดพริกไทยป่น และปลอกไข่สีน้ำตาลตามซอกท่อ",
    vec: [["แมลงสาบ (Cockroaches)", 1], ["ยุงลายบ้าน (Aedes aegypti)", 0]],
    sanTip: "💡 <b>สุขาภิบาล (ตัดแหล่งน้ำและคราบไขมัน):</b> ล้างคราบไขมัน ซ่อมท่อน้ำรั่ว เช็ดพื้นให้แห้ง และอุดรอยแตก",
    sanOpt: [["ล้างคราบไขมัน ซ่อมน้ำรั่ว เช็ดพื้นแห้ง และอุดรอยแตก", 1, "ตัดแหล่งน้ำและคราบไขมัน แมลงสาบหายไปแล้ว!"], ["ฉีดสเปรย์กำจัดแมลงทับคราบไขมันหนาๆ", 0, "ไม่ยั่งยืน! คราบไขมันเคลือบสารเคมีทำให้เสื่อมฤทธิ์เร็ว"]],
    ctrl: "1) ไม่ใช้สารเคมี: ฝาท่อกันแมลงย้อนกลับ + กับดักกาว<br>2) ใช้สารเคมี: หยอดเจลกำจัดแมลงสาบตามซอกมุมอับ",
    eval: "วางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 7 วัน"
  },
  trash: {
    title: "จุดที่ 3: จุดพักขยะและเศษอาหาร", step: 1, done: false,
    zoom: '<svg viewBox="0 0 260 95" style="width:100%;background:#0f172a;border-radius:8px;border:1px solid #475569;"><ellipse cx="130" cy="75" rx="80" ry="15" fill="#facc15"/><circle cx="105" cy="45" r="7" fill="#10b981"/><circle cx="155" cy="40" r="7" fill="#10b981"/><text x="125" y="20" fill="#fbbf24" font-size="11">🔍 ภาพขยาย: เศษอาหารเปิดฝา + แมลงวันหัวเขียวตอม</text></svg>',
    clue: "พบเศษอาหารล้นถังขยะที่เปิดฝา มีตัวหนอนแมลงวันและฝูงแมลงวันหัวเขียวบินตอมจำนวนมาก",
    vec: [["แมลงวันบ้าน/แมลงวันหัวเขียว (Flies)", 1], ["ปลวกไม้แห้ง (Termites)", 0]],
    sanTip: "💡 <b>สุขาภิบาล (ตัดแหล่งอาหารและที่วางไข่):</b> คัดแยกขยะเปียกใส่ถุงดำมัดปากให้สนิท ปิดฝาถังขยะมิดชิด",
    sanOpt: [["คัดแยกขยะ มัดปากถุง และปิดฝาถังขยะให้มิดชิด", 1, "ตัดแหล่งอาหารและกลิ่นดึงดูด ฝูงแมลงวันหายไปแล้ว!"], ["ฉีดพ่นสเปรย์ฆ่าแมลงโดยไม่ปิดฝาถังขยะ", 0, "ผิดหลัก! กลิ่นอาหารจะดึงดูดแมลงวันฝูงใหม่เข้ามาอีก"]],
    ctrl: "1) ไม่ใช้สารเคมี: ม่านพลาสติกริ้ว/มุ้งลวด + กับดักกาว<br>2) ใช้สารเคมี: วางเหยื่อพิษกำจัดแมลงวัน (Fly Bait) ภายนอก",
    eval: "ตรวจนับดัชนีความชุกชุมแมลงวัน (Fly Grill Index ≤ 10 ตัว)"
  }
};
var cur = null, score = 0, cnt = 0;
function openZone(id) { cur = id; render(); }
function render() {
  var z = DATA[cur], p = document.getElementById("panel"), g = document.getElementById("guide");
  var bx = "background:#0f172a;padding:10px;border-radius:8px;margin:8px 0;border-left:4px solid #38bdf8;";
  var bt = "width:100%;text-align:left;padding:9px;margin:4px 0;background:#0f172a;color:#fff;border:1px solid #475569;border-radius:8px;cursor:pointer;font-size:13px;";
  var pr = "width:100%;padding:10px;margin-top:8px;background:#10b981;color:#064e3b;font-weight:bold;border:none;border-radius:8px;cursor:pointer;font-size:13.5px;";
  if (z.done) { p.innerHTML = '<div style="' + bx + 'border-color:#10b981;">✅ <b>' + z.title + '</b> จัดการครบ 5 ขั้นตอนเรียบร้อยแล้ว</div>'; return; }
  var h = '<h4 style="color:#fbbf24;margin:4px 0;">' + z.title + ' (ขั้นที่ ' + z.step + '/5)</h4>' + z.zoom;
  if (z.step === 1) {
    g.innerHTML = "👉 <b>ขั้นที่ 1 (สำรวจ):</b> ดูภาพขยายและหลักฐาน แล้วกดไปขั้นที่ 2";
    h += '<div style="' + bx + '"><b>1. ผลการสำรวจ:</b><br>' + z.clue + '</div><button style="' + pr + '" onclick="nxt(10)">บันทึกผลสำรวจ → ขั้นที่ 2 ➡️</button>';
  } else if (z.step === 2) {
    g.innerHTML = "👉 <b>ขั้นที่ 2 (จำแนกชนิด):</b> ระบุชนิดพาหะนำโรคจากภาพขยาย";
    h += '<p><b>2. พาหะนำโรคเป้าหมายคือชนิดใด?</b></p>';
    z.vec.forEach(function(v, i) { h += '<button style="' + bt + '" onclick="chkV(' + i + ')">🦠 ' + v[0] + '</button>'; });
  } else if (z.step === 3) {
