import streamlit as st

st.set_page_config(page_title="5 ขั้นตอนจัดการพาหะในห้องครัว", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.8rem 1.5rem 0rem 1.5rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

if "zone" not in st.session_state:
    st.session_state.zone = "ถังขยะเปิดฝา"
if "steps" not in st.session_state:
    st.session_state.steps = {"ถังขยะเปิดฝา": 1, "กองลังกระดาษ": 1, "อ่างล้างจาน": 1}
if "score" not in st.session_state:
    st.session_state.score = 0

DATA = {
    "ถังขยะเปิดฝา": {
        "vec": "แมลงวันบ้าน (Housefly)",
        "clue": "พบเศษอาหารล้นถังขยะที่เปิดฝา มีตัวหนอนและแมลงวันบินวนตอมจำนวนมาก",
        "v_opts": ["แมลงวันบ้าน (Housefly)", "ยุงลายบ้าน (Aedes aegypti)", "ปลวกไม้แห้ง"],
        "san_tip": "แยกขยะเปียกใส่ถุงดำมัดปากให้สนิท ปิดฝาถังขยะมิดชิด และล้างพื้นที่ไม่ให้มีกลิ่น",
        "san_opts": ["คัดแยกขยะ มัดปากถุง และปิดฝาถังขยะให้มิดชิด", "ฉีดสเปรย์ฆ่าแมลงทันทีโดยไม่ปิดฝาถังขยะ"],
        "ctrl": "1) ไม่ใช้สารเคมี: ติดม่านพลาสติกริ้ว/มุ้งลวด + กับดักกาวเหนียว\n2) ใช้สารเคมี: วางเหยื่อพิษกำจัดแมลงวัน (Fly Bait) ภายนอกอาคาร",
        "eval": "ตรวจนับดัชนีความชุกชุมของแมลงวัน (Fly Grill Index) ให้ต่ำกว่าเกณฑ์ (≤ 10 ตัว)"
    },
    "กองลังกระดาษ": {
        "vec": "หนูนอร์เวย์ / หนูท้องขาว (Rodents)",
        "clue": "พบรอยกัดแทะมุมกล่องกระดาษ เม็ดมูลสีดำเรียวยาวหัวท้ายแหลมขนาด 1.5 ซม.",
        "v_opts": ["หนูนอร์เวย์ / หนูท้องขาว (Rodents)", "แมลงสาบเยอรมัน", "มดเหม็น"],
        "san_tip": "ทำลายที่หลบซ่อนโดยรื้อกองลังรกชิดผนัง จัดวางวัตถุดิบบนชั้นสูงจากพื้น 15-30 ซม.",
        "san_opts": ["รื้อกองลัง จัดของขึ้นชั้นสูงจากพื้น 30 ซม. ห่างผนัง", "วางยาเบื่อหนูไว้ใต้กองลังกระดาษรกๆ"],
        "ctrl": "1) ไม่ใช้สารเคมี: อุดช่องโหว่ประตู/ท่อให้เล็กกว่า 0.6 ซม. + กรงดักหนู\n2) ใช้สารเคมี: วางเหยื่อพิษในกล่องสถานีเหยื่อ (Bait Station)",
        "eval": "ตรวจเช็กปริมาณเหยื่อที่พร่องลงและสำรวจร่องรอยมูลหนูใหม่ภายใน 7-14 วัน"
    },
    "อ่างล้างจาน": {
        "vec": "แมลงสาบ (Cockroaches)",
        "clue": "พบคราบไขมันหนา พื้นเปียกแฉะ เม็ดมูลคล้ายเม็ดพริกไทยป่น และปลอกไข่สีน้ำตาล",
        "v_opts": ["แมลงสาบ (Cockroaches)", "ยุงก้นปล่อง", "เห็บและหมัด"],
        "san_tip": "ตัดแหล่งน้ำและคราบไขมัน ล้างทำความสะอาดท่อ ซ่อมจุดน้ำรั่ว และเช็ดพื้นให้แห้งสนิท",
        "san_opts": ["ล้างคราบไขมัน ซ่อมน้ำรั่ว เช็ดพื้นแห้ง และอุดรอยแตกผนัง", "ฉีดสเปรย์กำจัดแมลงทับคราบไขมันหนาๆ"],
        "ctrl": "1) ไม่ใช้สารเคมี: ติดตั้งฝาท่อกันแมลงย้อนกลับ + กับดักกาว\n2) ใช้สารเคมี: หยอดเจลกำจัดแมลงสาบตามซอกมุมอับที่ปลอดภัย",
        "eval": "สุ่มวางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 1 สัปดาห์"
    }
}

z = st.session_state.zone
cur_step = st.session_state.steps[z]
is_clean = cur_step >= 4
done_zones = sum(1 for s in st.session_state.steps.values() if s >= 6)

left_col, right_col = st.columns([1.25, 1], gap="medium")

with left_col:
    c_trash = st.session_state.steps["ถังขยะเปิดฝา"] >= 4
    c_boxes = st.session_state.steps["กองลังกระดาษ"] >= 4
    c_sink = st.session_state.steps["อ่างล้างจาน"] >= 4

    flies_art = "" if c_trash else '<g><animateTransform attributeName="transform" type="translate" values="0,0; 10,-8; -8,-12; 6,-4; 0,0" dur="2.2s" repeatCount="indefinite"/><ellipse cx="122" cy="138" rx="6" ry="3.5" fill="#1e293b"/><ellipse cx="120" cy="133" rx="5" ry="2.5" fill="#cbd5e1" opacity="0.85"/><ellipse cx="124" cy="133" rx="5" ry="2.5" fill="#cbd5e1" opacity="0.85"/></g><g><animateTransform attributeName="transform" type="translate" values="0,0; -12,-6; 8,-14; -5,-3; 0,0" dur="1.8s" repeatCount="indefinite"/><ellipse cx="155" cy="132" rx="6" ry="3.5" fill="#1e293b"/><ellipse cx="153" cy="127" rx="5" ry="2.5" fill="#cbd5e1" opacity="0.85"/><ellipse cx="157" cy="127" rx="5" ry="2.5" fill="#cbd5e1" opacity="0.85"/></g>'
    rat_art = "" if c_boxes else '<g><animateTransform attributeName="transform" type="translate" values="0,0; -22,0; -22,0; 0,0" dur="3.5s" repeatCount="indefinite"/><path d="M 285 256 Q 315 245 328 258" stroke="#f472b6" stroke-width="3" fill="none"/><ellipse cx="265" cy="255" rx="22" ry="11" fill="#64748b"/><circle cx="245" cy="253" r="9" fill="#64748b"/><circle cx="251" cy="244" r="6" fill="#94a3b8"/><circle cx="242" cy="251" r="2" fill="#0f172a"/><circle cx="236" cy="254" r="2.5" fill="#f472b6"/><ellipse cx="220" cy="266" rx="4" ry="2" fill="#1e293b"/><ellipse cx="232" cy="268" rx="4" ry="2" fill="#1e293b"/></g>'
    roach_art = "" if c_sink else '<rect x="450" y="185" width="135" height="25" fill="#84a98c" opacity="0.6"/><g><animateTransform attributeName="transform" type="translate" values="0,0; 35,0; 35,2; 0,0" dur="2.8s" repeatCount="indefinite"/><ellipse cx="475" cy="176" rx="12" ry="6" fill="#7c2d12"/><circle cx="486" cy="176" r="4" fill="#451a03"/><path d="M 489 174 Q 502 165 508 167 M 489 178 Q 502 186 508 184" stroke="#7c2d12" stroke-width="1.5" fill="none"/></g><g><animateTransform attributeName="transform" type="translate" values="0,0; -30,0; 0,0" dur="2.4s" repeatCount="indefinite"/><ellipse cx="555" cy="256" rx="12" ry="6" fill="#7c2d12"/><circle cx="544" cy="256" r="4" fill="#451a03"/><path d="M 541 254 Q 528 245 522 247 M 541 258 Q 528 266 522 264" stroke="#7c2d12" stroke-width="1.5" fill="none"/></g>'

    trash_svg = f'<g><polygon points="105,165 175,165 167,265 113,265" fill="#2563eb" stroke="#1d4ed8" stroke-width="2"/>{"" if c_trash else "<ellipse cx=140 cy=165 rx=33 ry=9 fill=#f59e0b />"}{flies_art}<rect x="{103 if c_trash else 35}" y="{157 if c_trash else 155}" width="74" height="8" rx="4" fill="#1d4ed8" transform="rotate({0 if c_trash else -22} 103 157)"/></g>'
    boxes_svg = f'<g><rect x="275" y="{165 if c_boxes else 185}" width="85" height="75" fill="#d9b38c" stroke="#b08968" stroke-width="2"/><rect x="290" y="{115 if c_boxes else 135}" width="65" height="50" fill="#e6ccb2" stroke="#b08968" stroke-width="2"/>{rat_art}</g>'
    sink_svg = f'<g><rect x="435" y="160" width="165" height="10" fill="#cbd5e1" stroke="#94a3b8" stroke-width="2"/><rect x="445" y="170" width="145" height="45" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/><rect x="445" y="215" width="8" height="50" fill="#94a3b8"/><rect x="582" y="215" width="8" height="50" fill="#94a3b8"/><path d="M518 160 L518 120 Q518 105 535 105 Q550 105 550 120" stroke="#64748b" stroke-width="5" fill="none"/>{roach_art}</g>'

    badge_x = 140 if z == "ถังขยะเปิดฝา" else (315 if z == "กองลังกระดาษ" else 515)
    badge_color = "#10b981" if is_clean else "#dc2626"
    vec_short = DATA[z]["vec"].split(" ")[0]

    svg_scene = f'<svg viewBox="0 0 680 295" style="width:100%;border-radius:12px;border:1px solid #cbd5e1;background:#f8fafc;"><defs><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M 25 0 L 0 0 0 25" fill="none" stroke="#e2e8f0" stroke-width="1"/></pattern></defs><rect width="680" height="240" fill="url(#grid)"/><rect y="240" width="680" height="55" fill="#cbd5e1"/><rect x="55" y="45" width="65" height="195" fill="#e2e8f0" stroke="#cbd5e1" stroke-width="3"/><rect x="235" y="75" width="130" height="6" fill="#94a3b8"/>{trash_svg}{boxes_svg}{sink_svg}<rect x="{badge_x - 90}" y="78" width="180" height="26" rx="13" fill="#ffffff" stroke="{badge_color}" stroke-width="2"/><text x="{badge_x}" y="95" fill="#0f172a" font-size="11.5" font-weight="bold" text-anchor="middle">{z} • {vec_short}</text></svg>'
    st.markdown(svg_scene, unsafe_allow_html=True)

    selected = st.segmented_control("เลือกจุดสำรวจ", ["ถังขยะเปิดฝา", "กองลังกระดาษ", "อ่างล้างจาน"], default=z, format_func=lambda x: f"✅ {x}" if st.session_state.steps[x] >= 6 else f"❗ {x} ({st.session_state.steps[x]}/5)", label_visibility="collapsed")
    if selected and selected != z:
        st.session_state.zone = selected
        st.rerun()

    c1, c2, c3 = st.columns(3)
    c1.info(f"**จุดตรวจ:** {z}")
    c2.warning(f"**พาหะ:** {vec_short if cur_step >= 3 else '❓ รอจำแนก'}")
    c3.success(f"**สภาพ:** {'สะอาดปลอดภัย' if is_clean else 'พบจุดเสี่ยง'}")

with right_col:
    t1, t2 = st.columns([2, 1])
    t1.markdown("#### 🔬 5 ขั้นตอนจัดการพาหะ")
    t2.markdown(f"**คะแนน:** **{st.session_state.score}** | **สำเร็จ:** **{done_zones}/3**")

    scols = st.columns(5)
    for idx, name in enumerate(["1.สำรวจ", "2.จำแนก", "3.สุขาภิบาล", "4.≥2วิธี", "5.ประเมิน"]):
        if cur_step > idx + 1:
            scols[idx].success(f"✅ {name}")
        elif cur_step == idx + 1:
            scols[idx].info(f"▶️ {name}")
        else:
            scols[idx].caption(f"⬜ {name}")

    with st.container(border=True):
        if cur_step == 1:
            st.markdown(f"**ขั้นที่ 1: สำรวจสภาพปัญหา ({z})**")
            st.info(f"🔍 **หลักฐาน:** {DATA[z]['clue']}")
            if st.button("บันทึกผลสำรวจ → ไปขั้นที่ 2 ➡️", type="primary", use_container_width=True):
                st.session_state.score += 10
                st.session_state.steps[z] = 2
                st.rerun()

        elif cur_step == 2:
            st.markdown(f"**ขั้นที่ 2: จำแนกชนิดแมลงและสัตว์ ({z})**")
            st.caption(f"หลักฐาน: {DATA[z]['clue']}")
            v_choice = st.radio("พาหะนำโรคเป้าหมายคือชนิดใด?", DATA[z]["v_opts"])
            if st.button("ยืนยันการจำแนกชนิด ➡️", type="primary", use_container_width=True):
                if v_choice == DATA[z]["vec"]:
                    st.session_state.score += 10
                    st.session_state.steps[z] = 3
                    st.rerun()
                else:
                    st.error("❌ ยังไม่ถูกต้อง ลองสังเกตรูปร่างสัตว์และร่องรอยอีกครั้ง")

        elif cur_step == 3:
            st.markdown(f"**ขั้นที่ 3: ปรับปรุงสุขาภิบาล ({z})**")
            st.success(f"💡 **คำแนะนำ:** {DATA[z]['san_tip']}")
            s_choice = st.radio("เลือกวิธีปรับปรุงสุขาภิบาล:", DATA[z]["san_opts"])
            if st.button("ดำเนินการปรับปรุงสุขาภิบาล ➡️", type="primary", use_container_width=True):
                               if s_choice == DATA[z]["san_opts"][0]:
                    st.session_state.score += 15
                    st.session_state.steps[z] = 4
                    st.rerun()
                else:
                    st.warning("⚠️ ผิดหลัก! ต้องตัดแหล่งอาหาร น้ำ และที่หลบซ่อนก่อนใช้สารเคมี")

        elif cur_step == 4:
            st.markdown(f"**ขั้นที่ 4: จัดการตั้งแต่ 2 วิธีการขึ้นไป ({z})**")
            st.info(DATA[z]["ctrl"])
            if st.button("ดำเนินการควบคุมทั้ง 2 วิธีร่วมกัน ➡️", type="primary", use_container_width=True):
                st.session_state.score += 15
                st.session_state.steps[z] = 5
                st.rerun()

        elif cur_step == 5:
            st.markdown(f"**ขั้นที่ 5: ติดตามประเมินผล ({z})**")
            st.info(f"📊 **การประเมินผล:** {DATA[z]['eval']}")
            if st.button("ยืนยันการประเมินผล และเสร็จสิ้นจุดนี้ ✅", type="primary", use_container_width=True):
                st.session_state.score += 10
                st.session_state.steps[z] = 6
                st.rerun()

        else:
            st.success(f"🎉 **{z}** จัดการครบทั้ง 5 ขั้นตอนเรียบร้อยแล้ว!")
            if done_zones == 3:
                st.balloons()
                st.markdown(f"#### 🏆 ภารกิจสำเร็จสมบูรณ์! (คะแนนรวม {st.session_state.score} คะแนน)")
                if st.button("🔄 เริ่มภารกิจใหม่อีกครั้ง", use_container_width=True):
                    st.session_state.clear()
                    st.rerun()
            else:
                st.info("👈 คลิกเลือกจุดถัดไปที่ปุ่มใต้ภาพห้องครัวด้านซ้ายมือ")

