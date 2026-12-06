<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="UTF-8">
<style>
  @import url('https://googleapis.com');
  * { box-sizing: border-box; font-family: 'Prompt', sans-serif; }
  body { margin: 0; overflow: hidden; background: #0f172a; color: #f8fafc; }
  #canvas-container { width: 100vw; height: 92vh; position: relative; }
  #top-bar {
    position: absolute; top: 12px; left: 12px; right: 390px;
    background: rgba(15, 23, 42, 0.9); border: 1px solid #334155;
    border-radius: 12px; padding: 12px 18px; z-index: 10;
  }
  .badge { background: #0284c7; color: white; padding: 3px 10px; border-radius: 20px; font-size: 12px; font-weight: 600; }
  #guide-text { margin: 6px 0 0 0; font-size: 14px; color: #e2e8f0; }
  #side-panel {
    position: absolute; top: 12px; right: 12px; bottom: 12px; width: 365px;
    background: rgba(15, 23, 42, 0.94); border: 1px solid #334155;
    border-radius: 14px; padding: 16px; z-index: 10; overflow-y: auto;
  }
  h2 { font-size: 18px; margin: 0 0 8px 0; color: #38bdf8; }
  h3 { font-size: 15px; margin: 10px 0 6px 0; color: #fbbf24; }
  p { font-size: 13px; line-height: 1.5; color: #cbd5e1; margin: 4px 0; }
  .steps-bar { display: flex; gap: 4px; margin-bottom: 12px; }
  .step-dot {
    flex: 1; text-align: center; font-size: 11px; padding: 5px 2px;
    background: #1e293b; border-radius: 6px; color: #64748b; border: 1px solid #334155;
  }
  .step-dot.active { background: #0284c7; color: #fff; font-weight: 600; border-color: #38bdf8; }
  .step-dot.done { background: #059669; color: #fff; border-color: #10b981; }
  .info-box {
    background: #1e293b; border-left: 4px solid #38bdf8;
    padding: 10px; border-radius: 6px; margin: 8px 0; font-size: 13px;
  }
  .sanitation-guide {
    background: rgba(16, 185, 129, 0.15); border: 1px solid #10b981;
    padding: 10px; border-radius: 8px; margin: 8px 0; font-size: 12.5px; color: #a7f3d0;
  }
  button.action-btn {
    width: 100%; text-align: left; padding: 10px 12px; margin: 5px 0;
    background: #1e293b; color: #f8fafc; border: 1px solid #475569;
    border-radius: 8px; cursor: pointer; font-size: 13px;
  }
  button.action-btn:hover { background: #0284c7; border-color: #38bdf8; }
  button.primary-btn {
    width: 100%; padding: 11px; margin-top: 10px; background: #10b981;
    color: #064e3b; font-weight: 700; border: none; border-radius: 8px; cursor: pointer; font-size: 14px;
  }
  .marker-label {
    position: absolute; background: rgba(220, 38, 38, 0.9); color: white;
    padding: 4px 10px; border-radius: 12px; font-size: 12px; font-weight: 600;
    pointer-events: none; transform: translate(-50%, -100%); border: 1px solid #fca5a5;
  }
  .marker-label.solved { background: rgba(5, 150, 105, 0.9); border-color: #6ee7b7; }
  #controls-hint {
    position: absolute; bottom: 14px; left: 14px; background: rgba(15, 23, 42, 0.8);
    padding: 6px 12px; border-radius: 8px; font-size: 12px; color: #94a3b8;
  }
</style>
<script src="https://cloudflare.com"></script>
<script src="https://jsdelivr.net"></script>
</head>
<body>
<div id="canvas-container">
  <div id="top-bar">
    <span class="badge">ภารกิจลงพื้นที่ตรวจสุขาภิบาลโรงอาหาร (3D Simulation)</span>
    <p id="guide-text">👉 <b>คำแนะนำ:</b> หมุนกล้องสำรวจห้องครัว แล้ว <b>คลิกที่วัตถุที่มีป้ายสีแดง</b> เพื่อเริ่มขั้นตอนที่ 1 (สำรวจสภาพปัญหา)</p>
  </div>
  <div id="controls-hint">🖱️ คลิกซ้ายลาก: หมุนมุมกล้อง | 🔄 ลูกกลิ้งเมาส์: ซูมเข้า-ออก | 👆 คลิกวัตถุ: ตรวจสอบ/แก้ไข</div>
  <div id="label-trash" class="marker-label">❗ 1. จุดพักขยะเปิดฝา</div>
  <div id="label-boxes" class="marker-label">❗ 2. กองลังกระดาษชิดผนัง</div>
  <div id="label-drain" class="marker-label">❗ 3. ท่อระบายน้ำและอ่างล้างจาน</div>
  <div id="side-panel">
    <h2>🔬 บันทึกนักสุขาภิบาล</h2>
    <div style="display:flex; justify-content:space-between; font-size:13px; margin-bottom:8px;">
      <span>จุดที่แก้ไขแล้ว: <b id="solved-count" style="color:#38bdf8;">0 / 3</b></span>
      <span>คะแนนวิชาการ: <b id="score-val" style="color:#10b981;">0</b></span>
    </div>
    <hr style="border-color:#334155; width:100%; margin:4px 0 10px 0;">
    <div id="panel-content">
      <div class="info-box">
        <b>หลัก 5 ขั้นตอนการจัดการแมลงและสัตว์พาหะ:</b><br>
        1️⃣ <b>สำรวจ (Inspection):</b> ตรวจหาร่องรอยและแหล่งเพาะพันธุ์<br>
        2️⃣ <b>จำแนกชนิด (ID):</b> ระบุชนิดพาหะจากหลักฐาน<br>
        3️⃣ <b>สุขาภิบาล (Sanitation):</b> ตัดอาหาร น้ำ ที่หลบซ่อน<br>
        4️⃣ <b>จัดการ ≥ 2 วิธี:</b> ใช้ทั้งวิธีไม่ใช้สารเคมี + ใช้สารเคมี<br>
        5️⃣ <b>ประเมินผล (Evaluation):</b> ติดตามผลหลังดำเนินการ
      </div>
      <p style="margin-top:12px; color:#fbbf24;">👈 กรุณาคลิกเลือกจุดเสี่ยงในฉาก 3 มิติทางซ้ายมือเพื่อเริ่มตรวจสอบ</p>
    </div>
  </div>
</div>

<script>
const ZONES = {
  trash: {
    name: "จุดพักขยะและเศษอาหารหลังครัว", step: 1, solved: false,
    clue: "พบเศษอาหารล้นถังขยะที่เปิดฝาทิ้งไว้ มีตัวหนอนแมลงวันไต่ตามขอบถัง และมีแมลงวันหัวเขียวบินตอมจำนวนมาก",
    vectors: [
      { text: "แมลงวันบ้านและแมลงวันหัวเขียว (Flies)", correct: true },
      { text: "ยุงลายบ้าน (Aedes aegypti)", correct: false },
      { text: "ปลวกไม้แห้ง (Drywood Termite)", correct: false }
    ],
    sanitationHint: "💡 <b>วิธีปรับปรุงสุขาภิบาล (ตัดแหล่งอาหารและที่วางไข่):</b> แยกขยะเปียกใส่ถุงดำมัดปากให้สนิท ใส่ในถังขยะที่มีฝาปิดมิดชิด และล้างพื้นที่ไม่ให้มีกลิ่นหมักหมม",
    sanitationChoices: [
      { text: "คัดแยกขยะเปียก มัดปากถุง และปิดฝาถังขยะให้มิดชิด", correct: true, msg: "ยอดเยี่ยม! การตัดแหล่งอาหารช่วยลดการวางไข่ของแมลงวันได้ทันที" },
      { text: "ฉีดพ่นสเปรย์ฆ่าแมลงทันทีโดยยังไม่ปิดฝาถังขยะ", correct: false, msg: "ผิดหลัก! หากไม่ปิดฝาถังขยะ กลิ่นอาหารจะดึงดูดแมลงวันฝูงใหม่เข้ามาเรื่อยๆ" }
    ],
    nonChem: "ติดตั้งม่านพลาสติกริ้ว/มุ้งลวดกันแมลงเข้าอาคาร และใช้กับดักกาวเหนียว",
    chem: "ใช้เหยื่อพิษกำจัดแมลงวัน (Fly Bait) บริเวณจุดพักขยะภายนอกอาคารอย่างปลอดภัย",
    evalText: "ตรวจนับดัชนีความชุกชุมของแมลงวัน (Fly Grill Index) ให้ต่ำกว่าเกณฑ์มาตรฐาน (≤ 10 ตัว)"
  },
  boxes: {
    name: "กองลังกระดาษและมุมผนังอับทึบ", step: 1, solved: false,
    clue: "พบรอยกัดแทะที่มุมกล่องกระดาษวางกองชิดผนัง มีเม็ดมูลสีดำเรียวยาวหัวท้ายแหลมขนาด 1.5 ซม. และพบช่องโหว่ใต้ประตูขนาด 1.5 ซม.",
    vectors: [
      { text: "หนูนอร์เวย์ / หนูท้องขาว (Rodents)", correct: true },
      { text: "แมลงสาบเยอรมัน (German Cockroach)", correct: false },
      { text: "มดเหม็น (Odorous House Ant)", correct: false }
    ],
    sanitationHint: "💡 <b>วิธีปรับปรุงสุขาภิบาล (ทำลายที่หลบซ่อน):</b> ยกเลิกการวางลังกระดาษรกชิดผนัง จัดวางของบนชั้นสูงจากพื้นอย่างน้อย 15-30 ซม. และเว้นระยะห่างจากผนัง",
    sanitationChoices: [
      { text: "รื้อกองลังกระดาษ จัดของขึ้นชั้นสูงจากพื้น 30 ซม. ห่างผนัง", correct: true, msg: "ถูกต้อง! การกำจัดแหล่งหลบซ่อนทำให้หนูไม่มีที่ทำรัง" },
      { text: "วางยาเบื่อหนูไว้ใต้กองลังกระดาษรกๆ", correct: false, msg: "ไม่เหมาะสม! หนูจะตายซุกอยู่ใต้กองลังส่งกลิ่นเน่าเหม็น" }
    ],
    nonChem: "ทำ Rodent-Proofing อุดช่องโหว่ประตู/ท่อให้เล็กกว่า 0.6 ซม. และวางกรงดักหนู",
    chem: "วางเหยื่อพิษกลุ่มสารต้านการแข็งตัวของเลือดในกล่องสถานีเหยื่อ (Bait Station)",
    evalText: "ตรวจเช็กปริมาณเหยื่อที่ถูกกินและสำรวจร่องรอยมูลหนูใหม่ภายใน 7-14 วัน"
  },
  drain: {
    name: "ท่อระบายน้ำและใต้อ่างล้างจาน", step: 1, solved: false,
    clue: "พบคราบไขมันจับตัวหนาตามซอกท่อและพื้นเปียกแฉะ มีกลิ่นอับ มีเม็ดมูลขนาดเล็กคล้ายเม็ดพริกไทยป่น และพบคราบไข่ (Ootheca) ตามซอกตู้",
    vectors: [
      { text: "แมลงสาบ (Cockroaches)", correct: true },
      { text: "ยุงก้นปล่อง (Anopheles)", correct: false },
      { text: "เห็บและหมัด (Ticks & Fleas)", correct: false }
    ],
    sanitationHint: "💡 <b>วิธีปรับปรุงสุขาภิบาล (ตัดแหล่งน้ำและคราบไขมัน):</b> ซ่อมท่อน้ำรั่ว เช็ดพื้นครัวให้แห้งก่อนปิดร้าน ล้างคราบไขมันในรางระบายน้ำ และอุดรอยแตกร้าว",
    sanitationChoices: [
      { text: "ล้างคราบไขมัน ซ่อมจุดน้ำรั่ว เช็ดพื้นให้แห้ง และอุดรอยแตกผนัง", correct: true, msg: "ถูกต้อง! แมลงสาบขาดน้ำและคราบไขมันไม่ได้ การทำครัวให้แห้งสะอาดคือหัวใจสำคัญ" },
      { text: "ฉีดสเปรย์กำจัดแมลงลงในท่อที่มีคราบไขมันหนา", correct: false, msg: "ไม่ยั่งยืน! คราบไขมันจะเคลือบสารเคมีทำให้เสื่อมฤทธิ์เร็ว" }
    ],
    nonChem: "ติดตั้งฝาปิดท่อระบายน้ำชนิดกันกลิ่น/กันแมลงย้อนกลับ และวางกับดักกาว",
    chem: "หยอดเจลกำจัดแมลงสาบ (Cockroach Gel Bait) ตามซอกมุมอับที่ปลอดภัยจากอาหาร",
    evalText: "สุ่มวางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 1 สัปดาห์"
  }
};

let activeZoneId = null, score = 0, solvedCount = 0;
const container = document.getElementById('canvas-container');
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x0f172a);
scene.fog = new THREE.Fog(0x0f172a, 12, 28);

const camera = new THREE.PerspectiveCamera(45, container.clientWidth / container.clientHeight, 0.1, 100);
camera.position.set(7, 6.5, 8.5);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(container.clientWidth, container.clientHeight);
container.appendChild(renderer.domElement);

const controls = new THREE.OrbitControls(camera, renderer.domElement);
controls.enableDamping = true;
controls.maxPolarAngle = Math.PI / 2 - 0.05;

scene.add(new THREE.AmbientLight(0xffffff, 0.6));
const dirLight = new THREE.DirectionalLight(0xffffff, 0.85);
dirLight.position.set(6, 10, 6);
scene.add(dirLight);

const floor = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), new THREE.MeshStandardMaterial({ color: 0x334155 }));
floor.rotation.x = -Math.PI / 2;
scene.add(floor);
scene.add(new THREE.GridHelper(10, 10, 0x475569, 0x1e293b));

const wallMat = new THREE.MeshStandardMaterial({ color: 0x1e293b });
const backWall = new THREE.Mesh(new THREE.BoxGeometry(10, 3.5, 0.2), wallMat);
backWall.position.set(0, 1.75, -5);
scene.add(backWall);
const leftWall = new THREE.Mesh(new THREE.BoxGeometry(0.2, 3.5, 10), wallMat);
leftWall.position.set(-5, 1.75, 0);
scene.add(leftWall);

const interactiveObjects = [];

// 1. Trash
