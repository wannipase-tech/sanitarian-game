import streamlit as st

st.set_page_config(page_title="5 ขั้นตอนจัดการพาหะในห้องครัว", page_icon="🔬", layout="centered")

if "zone" not in st.session_state:
    st.session_state.zone = "ถังขยะเปิดฝา"
if "steps" not in st.session_state:
    st.session_state.steps = {"ถังขยะเปิดฝา": 1, "กองลังกระดาษ": 1, "อ่างล้างจาน": 1}
if "score" not in st.session_state:
    st.session_state.score = 0

DATA = {
    "ถังขยะเปิดฝา": {
        "vector": "แมลงวันบ้าน",
        "bad": "เศษอาหารล้นถังและฝาเปิดค้าง",
        "good": "คัดแยกขยะมัดปากถุงและปิดฝาถังมิดชิด",
        "clue": "พบเศษอาหารล้นถังขยะที่เปิดฝา มีตัวหนอนและแมลงวันบินตอมจำนวนมาก",
        "v_opts": ["แมลงวันบ้าน", "ยุงลายบ้าน", "ปลวกไม้แห้ง"],
        "san_tip": "แยกขยะเปียกใส่ถุงดำมัดปากให้สนิท ปิดฝาถังขยะมิดชิด และล้างพื้นที่ไม่ให้มีกลิ่น",
        "san_opts": [
            "คัดแยกขยะ มัดปากถุง และปิดฝาถังขยะให้มิดชิด",
            "ฉีดสเปรย์ฆ่าแมลงทันทีโดยไม่ปิดฝาถังขยะ"
        ],
        "ctrl_non": "ติดตั้งม่านพลาสติกริ้ว/มุ้งลวดกันแมลง และใช้กับดักกาวเหนียว",
        "ctrl_chem": "วางเหยื่อพิษกำจัดแมลงวัน (Fly Bait) บริเวณจุดพักขยะภายนอกอาคาร",
        "eval": "ตรวจนับดัชนีความชุกชุมของแมลงวัน (Fly Grill Index) ให้ต่ำกว่าเกณฑ์ (≤ 10 ตัว)"
    },
    "กองลังกระดาษ": {
        "vector": "หนูนอร์เวย์ / หนูท้องขาว",
        "bad": "วางกองลังชิดผนัง พบรอยแทะและเม็ดมูลหนู",
        "good": "รื้อกองลัง จัดของขึ้นชั้นสูง 30 ซม. ห่างผนัง",
        "clue": "พบรอยกัดแทะมุมกล่องกระดาษ เม็ดมูลสีดำเรียวยาวหัวท้ายแหลมขนาด 1.5 ซม.",
        "v_opts": ["หนูนอร์เวย์ / หนูท้องขาว", "แมลงสาบเยอรมัน", "มดเหม็น"],
        "san_tip": "ทำลายที่หลบซ่อนโดยรื้อกองลังรกชิดผนัง จัดวางวัตถุดิบบนชั้นสูงจากพื้น 15-30 ซม.",
        "san_opts": [
            "รื้อกองลัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม. ห่างผนัง",
            "วางยาเบื่อหนูไว้ใต้กองลังกระดาษรกๆ"
        ],
        "ctrl_non": "ทำ Rodent-Proofing อุดช่องโหว่ประตู/ท่อให้เล็กกว่า 0.6 ซม. และวางกรงดัก",
        "ctrl_chem": "วางเหยื่อพิษกลุ่มสารต้านการแข็งตัวของเลือดในกล่อง Bait Station",
        "eval": "ตรวจเช็กปริมาณเหยื่อที่พร่องลงและสำรวจร่องรอยมูลหนูใหม่ภายใน 7-14 วัน"
    },
    "อ่างล้างจาน": {
        "vector": "แมลงสาบ",
        "bad": "มีน้ำขัง คราบไขมัน และเศษอาหารในอ่าง",
        "good": "ล้างคราบไขมัน ซ่อมน้ำรั่ว และเช็ดพื้นให้แห้ง",
        "clue": "พบคราบไขมันหนา พื้นเปียกแฉะ เม็ดมูลคล้ายเม็ดพริกไทยป่น และปลอกไข่สีน้ำตาล",
        "v_opts": ["แมลงสาบ", "ยุงก้นปล่อง", "เห็บและหมัด"],
        "san_tip": "ตัดแหล่งน้ำและคราบไขมัน ล้างทำความสะอาดท่อ ซ่อมจุดน้ำรั่ว และเช็ดพื้นให้แห้งสนิท",
        "san_opts": [
            "ล้างคราบไขมัน ซ่อมน้ำรั่ว เช็ดพื้นแห้ง และอุดรอยแตกผนัง",
            "ฉีดสเปรย์กำจัดแมลงทับคราบไขมันหนาๆ"
        ],
        "ctrl_non": "ติดตั้งฝาปิดท่อระบายน้ำชนิดกันกลิ่น/กันแมลงย้อนกลับ และวางกับดักกาว",
        "ctrl_chem": "หยอดเจลกำจัดแมลงสาบ (Cockroach Gel Bait) ตามซอกมุมอับที่ปลอดภัย",
        "eval": "สุ่มวางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 1 สัปดาห์"
    }
}

z = st.session_state.zone
cur_step = st.session_state.steps[z]
is_clean = cur_step >= 4
is_done = cur_step >= 6
done_zones = sum(1 for s in st.session_state.steps.values() if s >= 6)

# แถบคะแนนด้านบน
top1, top2 = st.columns([2, 1])
top1.markdown("### 🔬 ภารกิจ 5 ขั้นตอนจัดการพาหะนำโรค")
top2.metric("คะแนนรวม / จุดที่สำเร็จ", f"{st.session_state.score} คะแนน", f"สำเร็จ {done_zones}/3 จุด")

# สร้างภาพ SVG ห้องครัวตามสถานะจริงของแต่ละจุด
c_trash = st.session_state.steps["ถังขยะเปิดฝา"] >= 4
c_boxes = st.session_state.steps["กองลังกระดาษ"] >= 4
c_sink = st.session_state.steps["อ่างล้างจาน"] >= 4

trash_svg = f'''
  <g>
    <polygon points="105,165 175,165 167,265 113,265" fill="#2563eb" stroke="#1d4ed8" stroke-width="2"/>
    {"" if c_trash else '<ellipse cx="140" cy="165" rx="33" ry="9" fill="#f59e0b"/><circle cx="125" cy="140" r="3" fill="#1e293b"/><circle cx="155" cy="135" r="3" fill="#1e293b"/><circle cx="140" cy="125" r="3" fill="#1e293b"/>'}
    <rect x="{103 if c_trash else 35}" y="{157 if c_trash else 155}" width="74" height="8" rx="4" fill="#1d4ed8" transform="rotate({0 if c_trash else -22} 103 157)"/>
  </g>
'''

boxes_svg = f'''
  <g>
    <rect x="275" y="{165 if c_boxes else 185}" width="85" height="75" fill="#d9b38c" stroke="#b08968" stroke-width="2"/>
    <rect x="290" y="{115 if c_boxes else 135}" width="65" height="50" fill="#e6ccb2" stroke="#b08968" stroke-width="2"/>
    {"" if c_boxes else '<ellipse cx="265" cy="255" rx="18" ry="8" fill="#64748b"/><circle cx="280" cy="253" r="6" fill="#64748b"/><path d="M247 255 Q225 248 218 258" stroke="#fda4af" stroke-width="2.5" fill="none"/><ellipse cx="235" cy="264" rx="4" ry="2" fill="#1e293b"/><ellipse cx="248" cy="266" rx="4" ry="2" fill="#1e293b"/>'}
  </g>
'''

sink_svg = f'''
  <g>
    <rect x="435" y="160" width="165" height="10" fill="#cbd5e1" stroke="#94a3b8" stroke-width="2"/>
    <rect x="445" y="170" width="145" height="45" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/>
    <rect x="445" y="215" width="8" height="50" fill="#94a3b8"/><rect x="582" y="215" width="8" height="50" fill="#94a3b8"/>
    <path d="M518 160 L518 120 Q518 105 535 105 Q550 105 550 120" stroke="#64748b" stroke-width="5" fill="none"/>
    {"" if c_sink else '<rect x="450" y="185" width="135" height="25" fill="#84a98c" opacity="0.6"/><ellipse cx="475" cy="175" rx="10" ry="5" fill="#7c2d12"/><ellipse cx="545" cy="255" rx="10" ry="5" fill="#7c2d12"/>'}
  </g>
'''

badge_x = 140 if z == "ถังขยะเปิดฝา" else (315 if z == "กองลังกระดาษ" else 515)
badge_color = "#10b981" if is_clean else "#059669"

svg_scene = f"""
<svg viewBox="0 0 680 300" style="width:100%;border-radius:14px;border:1px solid #e2e8f0;background:#f8fafc;">
  <defs><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M 25 0 L 0 0 0 25" fill="none" stroke="#e2e8f0" stroke-width="1"/></pattern></defs>
  <rect width="680" height="240" fill="url(#grid)"/><rect y="240" width="680" height="60" fill="#cbd5e1"/>
  <rect x="55" y="45" width="65" height="195" fill="#e2e8f0" stroke="#cbd5e1" stroke-width="3"/>
  <rect x="235" y="75" width="130" height="6" fill="#94a3b8"/>
  {trash_svg}{boxes_svg}{sink_svg}
  <rect x="{badge_x - 85}" y="82" width="170" height="26" rx="13" fill="#ffffff" stroke="{badge_color}" stroke-width="2"/>
  <text x="{badge_x}" y="99" fill="#0f172a" font-size="11.5" font-weight="bold" text-anchor="middle">{z} • {DATA[z]['vector']}</text>
</svg>
"""
st.markdown(svg_scene, unsafe_allow_html=True)

# แถบข้อมูล 3 คอลัมน์
c1, c2, c3 = st.columns(3)
c1.caption("จุดตรวจพบ")
c1.markdown(f"**{z}**")
c2.caption("สัตว์พาหะ")
c2.markdown(f"**{DATA[z]['vector'] if cur_step >= 3 else '❓ รอการจำแนกชนิด'}**")
c3.caption("สภาพแวดล้อม")
c3.markdown(f"**{DATA[z]['good'] if is_clean else DATA[z]['bad']}**")

# ปุ่มเลือกจุดสำรวจ
st.write("**เลือกจุดสำรวจ (คลิกสลับจุดได้ตลอดเวลา)**")
zones_list = ["ถังขยะเปิดฝา", "กองลังกระดาษ", "อ่างล้างจาน"]
selected = st.segmented_control(
    "เลือกจุดสำรวจ",
    zones_list,
    default=z,
    format_func=lambda x: f"✅ {x}" if st.session_state.steps[x] >= 6 else f"❗ {x} (ขั้น {st.session_state.steps[x]}/5)",
    label_visibility="collapsed"
)
if selected and selected != z:
    st.session_state.zone = selected
    st.rerun()

st.divider()

# แถบความคืบหน้า 5 ขั้นตอนของจุดที่เลือก
step_names = ["1.สำรวจ", "2.จำแนก", "3.สุขาภิบาล", "4.≥2วิธี", "5.ประเมินผล"]
scols = st.columns(5)
for idx, name in enumerate(step_names):
    if cur_step > idx + 1:
        scols[idx].success(f"✅ {name}")
    elif cur_step == idx + 1:
        scols[idx].info(f"▶️ {name}")
    else:
        scols[idx].caption(f"⬜ {name}")

# เนื้อหาการเล่นทีละขั้นตอน (1 -> 5)
with st.container(border=True):
    if cur_step == 1:
        st.subheader(f"ขั้นที่ 1: สำรวจสภาพปัญหา ({z})")
        st.info(f"🔍 **หลักฐานที่ตรวจพบ:** {DATA[z]['clue']}")
        if st.button("บันทึกผลสำรวจ → ไปขั้นที่ 2 (จำแนกชนิด) ➡️", type="primary"):
            st.session_state.score += 10
            st.session_state.steps[z] = 2
            st.rerun()

    elif cur_step == 2:
        st.subheader(f"ขั้นที่ 2: จำแนกชนิดแมลงและสัตว์ ({z})")
        st.write(f"หลักฐาน: *{DATA[z]['clue']}*")
        v_choice = st.radio("จากร่องรอยที่พบ พาหะนำโรคเป้าหมายคือชนิดใด?", DATA[z]["v_opts"])
        if st.button("ยืนยันการจำแนกชนิด ➡️", type="primary"):
            if v_choice == DATA[z]["vector"]:
                st.session_state.score += 10
                st.session_state.steps[z] = 3
                st.rerun()
            else:
                st.error("❌ ยังไม่ถูกต้อง ลองสังเกตร่องรอยและแหล่งอาศัยอีกครั้งครับ")

    elif cur_step == 3:
        st.subheader(f"ขั้นที่ 3: ปรับปรุงสุขาภิบาล ({z})")
        st.success(f"💡 **คำแนะนำทางวิชาการ:** {DATA[z]['san_tip']}")
        s_choice = st.radio("เลือกวิธีการปรับปรุงสุขาภิบาล:", DATA[z]["san_opts"])
        if st.button("ดำเนินการปรับปรุงสุขาภิบาล ➡️", type="primary"):
            if s_choice == DATA[z]["san_opts"][0]:
                st.session_state.score += 15
                st.session_state.steps[z] = 4
                st.rerun()
            else:
                st.warning("⚠️ ไม่เหมาะสม! ต้องจัดการสุขาภิบาลเพื่อตัดอาหาร น้ำ และที่หลบซ่อนก่อนใช้สารเคมี")

    elif cur_step == 4:
        st.subheader(f"ขั้นที่ 4: จัดการโดยใช้ตั้งแต่ 2 วิธีการขึ้นไป ({z})")
        st.write("ผสมผสาน **วิธีไม่ใช้สารเคมี** ร่วมกับ **วิธีใช้สารเคมี** เพื่อควบคุมอย่างยั่งยืน:")
        st.markdown(f"- **1️⃣ วิธีไม่ใช้สารเคมี:** {DATA[z]['ctrl_non']}")
        st.markdown(f"- **2️⃣ วิธีใช้สารเคมี:** {DATA[z]['ctrl_chem']}")
        if st.button("ดำเนินการควบคุมทั้ง 2 วิธีร่วมกัน ➡️", type="primary"):
            st.session_state.score += 15
            st.session_state.steps[z] = 5
            st.rerun()

        elif cur_step == 5:
        st.subheader(f"ขั้นที่ 5: ติดตามประเมินผล ({z})")
        st.info(f"📊 **แผนการติดตามประเมินผล:** {DATA[z]['eval']}")
        if st.button("ยืนยันการประเมินผล และเสร็จสิ้นจุดนี้ ✅", type="primary"):
            st.session_state.score += 10
            st.session_state.steps[z] = 6
            st.rerun()
            st.session_state.steps[z] = 6
            st.rerun()

    elif cur_step >= 6:
        st.success(f"🎉 **{z}** ได้รับการจัดการครบทั้ง 5 ขั้นตอนเรียบร้อยแล้ว!")
        if done_zones == 3:
            st.balloons()
            st.markdown(f"### 🏆 ภารกิจสำเร็จสมบูรณ์! คุณจัดการห้องครัวครบทั้ง 3 จุด (คะแนนรวม {st.session_state.score} คะแนน)")
            if st.button("🔄 เริ่มภารกิจใหม่อีกครั้ง"):
                for k in list(st.session_state.keys()):
                    del st.session_state[k]
                st.rerun()
        else:
            st.write("👈 กรุณาคลิกเลือกจุดถัดไปที่ปุ่มด้านบนเพื่อทำภารกิจต่อ")

