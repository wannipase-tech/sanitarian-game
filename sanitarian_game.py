import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Sanitarian Field Simulator", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.5rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

html_code = """
<div id="app" style="width:100%;height:750px;background:#0f172a;color:#f8fafc;font-family:sans-serif;display:flex;gap:12px;padding:12px;box-sizing:border-box;">
  <!-- ฝั่งซ้าย: ฉากห้องครัวโรงอาหารจำลอง -->
  <div style="flex:1.6;background:#1e293b;border-radius:12px;border:1px solid #334155;position:relative;overflow:hidden;display:flex;flex-direction:column;">
    <div style="padding:12px 16px;background:#0f172a;border-bottom:1px solid #334155;display:flex;justify-content:space-between;align-items:center;">
      <div>
        <span style="background:#0284c7;padding:3px 10px;border-radius:12px;font-size:12px;font-weight:bold;">สถานที่: โรงอาหารและครัวกลาง</span>
        <div id="guide" style="font-size:13px;margin-top:4px;color:#e2e8f0;">👉 <b>คลิกที่จุดเสี่ยงในภาพห้องครัว</b> เพื่อใช้กล้องส่องขยายตรวจสอบหลักฐาน</div>
      </div>
      <div style="text-align:right;font-size:13px;">แก้ไขแล้ว: <b id="cnt" style="color:#38bdf8;">0/3</b> | คะแนน: <b id="sc" style="color:#10b981;">0</b></div>
    </div>
    <!-- ภาพฉากห้องครัว SVG สมจริง -->
    <svg id="scene" viewBox="0 0 800 520" style="width:100%;height:100%;background:linear-gradient(#334155 60%, #1e293b 60%);">
      <!-- ผนังกระเบื้องและหน้าต่าง -->
      <rect x="40" y="30" width="720" height="270" fill="#475569" rx="6"/>
      <rect x="70" y="55" width="160" height="110" fill="#bae6fd" stroke="#94a3b8" stroke-width="6"/>
      <line x1="150" y1="55" x2="150" y2="165" stroke="#94a3b8" stroke-width="4"/>
      <text x="400" y="52" fill="#cbd5e1" font-size="14" text-anchor="middle" font-weight="bold">พื้นที่เตรียมอาหารและล้างทำความสะอาด (คลิกจุดเสี่ยงเพื่อส่องขยาย)</text>
      
      <!-- จุดที่ 2: กองลังกระดาษชิดผนัง (ซ้ายล่าง) -->
      <g id="obj-boxes" style="cursor:pointer;" onclick="openZone('boxes')">
        <rect x="65" y="240" width="110" height="85" fill="#d97706" stroke="#92400e" stroke-width="3"/>
        <rect x="85" y="175" width="85" height="65" fill="#f59e0b" stroke="#92400e" stroke-width="3"/>
        <path d="M65 325 L80 310 L90 325 Z" fill="#1e293b"/>
        <!-- ตัวหนู -->
        <g id="rat-art" transform="translate(185,305)">
          <ellipse cx="0" cy="0" rx="22" ry="11" fill="#64748b"/>
          <circle cx="18" cy="-3" r="8" fill="#64748b"/>
          <circle cx="14" cy="-10" r="5" fill="#94a3b8"/>
          <path d="M-22 0 Q-45 -10 -55 5" stroke="#fda4af" stroke-width="3" fill="none"/>
        </g>
        <rect x="60" y="135" width="150" height="26" rx="13" fill="#dc2626"/>
        <text x="135" y="152" fill="#fff" font-size="12" text-anchor="middle" font-weight="bold">❗ 1. กองลังชิดผนัง</text>
      </g>

      <!-- จุดที่ 3: อ่างล้างจานสแตนเลสและท่อน้ำ (ตรงกลาง) -->
      <g id="obj-drain" style="cursor:pointer;" onclick="openZone('drain')">
        <rect x="300" y="210" width="210" height="110" fill="#94a3b8" stroke="#64748b" stroke-width="3"/>
        <rect x="315" y="220" width="180" height="20" fill="#cbd5e1"/>
        <path d="M405 210 L405 175 Q405 160 420 160 L425 170" stroke="#e2e8f0" stroke-width="6" fill="none"/>
        <!-- แอ่งน้ำขังและคราบไขมัน -->
        <ellipse id="puddle-art" cx="405" cy="345" rx="95" ry="22" fill="#0284c7" opacity="0.75"/>
        <!-- แมลงสาบ -->
        <g id="roach-art" transform="translate(380,342)">
          <ellipse cx="0" cy="0" rx="14" ry="7" fill="#78350f"/>
          <path d="M12 -3 Q24 -12 30 -10 M12 3 Q24 12 30 10" stroke="#78350f" stroke-width="1.5" fill="none"/>
        </g>
        <rect x="320" y="125" width="170" height="26" rx="13" fill="#dc2626"/>
        <text x="405" y="142" fill="#fff" font-size="12" text-anchor="middle" font-weight="bold">❗ 2. อ่างล้างจาน/ท่อน้ำ</text>
      </g>

      <!-- จุดที่ 1: จุดพักขยะเปิดฝา (ขวา) -->
      <g id="obj-trash" style="cursor:pointer;" onclick="openZone('trash')">
        <polygon points="610,220 700,220 690,330 620,330" fill="#ef4444" stroke="#991b1b" stroke-width="3"/>
        <ellipse cx="655" cy="220" rx="45" ry="12" fill="#facc15"/>
        <rect id="lid-art" x="685" y="185" width="75" height="12" rx="5" fill="#b91c1c" transform="rotate(35 685 185)"/>
        <!-- ฝูงแมลงวัน -->
        <g id="flies-art" fill="#0f172a">
          <circle cx="635" cy="190" r="4"/><circle cx="660" cy="175" r="4"/><circle cx="680" cy="195" r="4"/><circle cx="650" cy="160" r="4"/>
        </g>
        <rect x="580" y="125" width="150" height="26" rx="13" fill="#dc2626"/>
        <text x="655" y="142" fill="#fff" font-size="12" text-anchor="middle" font-weight="bold">❗ 3. ถังขยะเปิดฝา</text>
      </g>
    </svg>
  </div>

  <!-- ฝั่งขวา: กล้องส่องขยาย + 5 ขั้นตอนจัดการพาหะ -->
  <div style="flex:1;background:#1e293b;border-radius:12px;border:1px solid #334155;padding:16px;overflow-y:auto;display:flex;flex-direction:column;">
    <h3 style="margin:0 0 8px 0;color:#38bdf8;">🔬 กล้องส่องขยาย & บันทึก 5 ขั้นตอน</h3>
    <div id="panel" style="font-size:13.5px;line-height:1.55;">
      <div style="background:#0f172a;padding:12px;border-radius:8px;border-left:4px solid #38bdf8;">
        <b>ขั้นตอนการปฏิบัติงานอนามัยสิ่งแวดล้อม:</b><br>
        1️⃣ <b>สำรวจ (Inspection):</b> ส่องขยายดูร่องรอยจริง<br>
        2️⃣ <b>จำแนกชนิด (ID):</b> ระบุชนิดสัตว์/แมลงพาหะ<br>
        3️⃣ <b>สุขาภิบาล (Sanitation):</b> ตัดอาหาร น้ำ ที่หลบซ่อน<br>
        4️⃣ <b>จัดการ ≥ 2 วิธี:</b> ไม่ใช้สารเคมี + ใช้สารเคมี<br>
        5️⃣ <b>ประเมินผล (Evaluation):</b> ติดตามผลหลังทำ
      </div>
      <p style="color:#fbbf24;margin-top:14px;">👈 คลิกที่จุดเสี่ยงป้ายสีแดงในภาพห้องครัวด้านซ้ายเพื่อเริ่มส่องขยายตรวจสอบ</p>
    </div>
  </div>
</div>
"""

js_code = """
const DATA = {
  boxes: {
    title: "จุดที่ 1: กองลังกระดาษชิดผนัง", step: 1, done: false,
    zoomSvg: '<svg viewBox="0 0 260 110" style="width:100%;background:#0f172a;border-radius:8px;border:1px solid #475569;"><rect x="15" y="15" width="100" height="80" fill="#d97706"/><polygon points="115,95 95,75 115,70" fill="#0f172a"/><ellipse cx="165" cy="75" rx="28" ry="14" fill="#64748b"/><circle cx="188" cy="70" r="10" fill="#64748b"/><path d="M137 75 Q110 60 100 80" stroke="#fda4af" stroke-width="3" fill="none"/><ellipse cx="145" cy="95" rx="6" ry="2.5" fill="#000"/><ellipse cx="160" cy="98" rx="6" ry="2.5" fill="#000"/><text x="130" y="25" fill="#fbbf24" font-size="11">🔍 ภาพขยาย: รอยแทะลัง + มูลหัวท้ายแหลม 1.5 ซม.</text></svg>',
    clue: "พบรอยกัดแทะมุมกล่องกระดาษ เม็ดมูลสีดำเรียวยาวหัวท้ายแหลมขนาด 1.5 ซม. และพบหนูอาศัยตามซอก",
    vec: [["หนูนอร์เวย์ / หนูท้องขาว (Rodents)", 1], ["แมลงสาบเยอรมัน (Cockroaches)", 0]],
    sanTip: "💡 <b>วิธีปรับปรุงสุขาภิบาล (ทำลายที่หลบซ่อน):</b> รื้อกองลังกระดาษรกชิดผนัง จัดวางวัตถุดิบบนชั้นสูงจากพื้น 15-30 ซม. และเว้นระยะห่างจากผนัง",
    sanOpt: [["รื้อกองลัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม. ห่างผนัง", 1, "ทำลายแหล่งหลบซ่อน หนูไม่มีที่ทำรังแล้ว!"], ["วางยาเบื่อหนูไว้ใต้กองลังรกๆ", 0, "ผิดหลัก! หนูจะตายซุกใต้กองลังส่งกลิ่นเน่า"]],
    ctrl: "1) ไม่ใช้สารเคมี: อุดช่องโหว่ < 0.6 ซม. + วางกรงดักหนู<br>2) ใช้สารเคมี: วางเหยื่อพิษในกล่อง Bait Station ที่มิดชิด",
    eval: "ตรวจเช็กปริมาณเหยื่อที่ถูกกินและสำรวจร่องรอยมูลหนูใหม่ใน 7-14 วัน"
  },
  drain: {
    title: "จุดที่ 2: อ่างล้างจานและท่อระบายน้ำ", step: 1, done: false,
    zoomSvg: '<svg viewBox="0 0 260 110" style="width:100%;background:#0f172a;border-radius:8px;border:1px solid #475569;"><ellipse cx="130" cy="70" rx="90" ry="25" fill="#0284c7" opacity="0.6"/><ellipse cx="110" cy="68" rx="22" ry="11" fill="#78350f"/><path d="M130 63 Q155 45 170 50 M130 73 Q155 90 170 85" stroke="#92400e" stroke-width="2" fill="none"/><rect x="175" y="75" width="14" height="8" rx="3" fill="#451a03"/><text x="130" y="25" fill="#fbbf24" font-size="11">🔍 ภาพขยาย: คราบไขมัน + แมลงสาบ + ปลอกไข่ (Ootheca)</text></svg>',
    clue: "พบคราบไขมันหนา พื้นเปียกแฉะ เม็ดมูลเล็กคล้ายเม็ดพริกไทยป่น และปลอกไข่สีน้ำตาลตามซอกท่อ",
    vec: [["แมลงสาบ (Cockroaches)", 1], ["ยุงลายบ้าน (Aedes aegypti)", 0]],
    sanTip: "💡 <b>วิธีปรับปรุงสุขาภิบาล (ตัดแหล่งน้ำและคราบไขมัน):</b> ล้างคราบไขมันในรางระบายน้ำ ซ่อมจุดน้ำรั่ว เช็ดพื้นครัวให้แห้งสนิท และอุดรอยแตก",
    sanOpt: [["ล้างคราบไขมัน ซ่อมน้ำรั่ว เช็ดพื้นแห้ง และอุดรอยแตก", 1, "ตัดแหล่งน้ำและคราบไขมัน แมลงสาบหายไปแล้ว!"], ["ฉีดสเปรย์กำจัดแมลงทับคราบไขมันหนาๆ", 0, "ไม่ยั่งยืน! คราบไขมันเคลือบสารเคมีทำให้เสื่อมฤทธิ์เร็ว"]],
    ctrl: "1) ไม่ใช้สารเคมี: ติดตั้งฝาท่อกันแมลงย้อนกลับ + กับดักกาว<br>2) ใช้สารเคมี: หยอดเจลกำจัดแมลงสาบตามซอกมุมอับ",
    eval: "วางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 7 วัน"
  },
  trash: {
    title: "จุดที่ 3: จุดพักขยะและเศษอาหาร", step: 1, done: false,
    zoomSvg: '<svg viewBox="0 0 260 110" style="width:100%;background:#0f172a;border-radius:8px;border:1px solid #475569;"><ellipse cx="130" cy="85" rx="85" ry="18" fill="#facc15"/><circle cx="105" cy="50" r="8" fill="#10b981"/><ellipse cx="105" cy="42" rx="10" ry="4" fill="#cbd5e1"/><circle cx="155" cy="45" r="8" fill="#10b981"/><ellipse cx="155" cy="37" rx="10" ry="4" fill="#cbd5e1"/><text x="130" y="22" fill="#fbbf24" font-size="11">🔍 ภาพขยาย: เศษอาหารเปิดฝา + แมลงวันหัวเขียวตอม</text></svg>',
    clue: "พบเศษอาหารล้นถังขยะที่เปิดฝา มีตัวหนอนแมลงวันและฝูงแมลงวันหัวเขียวบินตอมจำนวนมาก",
    vec: [["แมลงวันบ้าน/แมลงวันหัวเขียว (Flies)", 1], ["ปลวกไม้แห้ง (Termites)", 0]],
    sanTip: "💡 <b>วิธีปรับปรุงสุขาภิบาล (ตัดแหล่งอาหารและที่วางไข่):</b> คัดแยกขยะเปียกใส่ถุงดำมัดปากให้สนิท ปิดฝาถังขยะมิดชิด และล้างพื้นที่ไม่ให้มีกลิ่น",
    sanOpt: [["คัดแยกขยะ มัดปากถุง และปิดฝาถังขยะให้มิดชิด", 1, "ตัดแหล่งอาหารและกลิ่นดึงดูด ฝูงแมลงวันหายไปแล้ว!"], ["ฉีดพ่นสเปรย์ฆ่าแมลงโดยไม่ปิดฝาถังขยะ", 0, "ผิดหลัก! กลิ่นอาหารจะดึงดูดแมลงวันฝูงใหม่เข้ามาอีก"]],
