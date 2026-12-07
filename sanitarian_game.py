import streamlit as st

st.set_page_config(page_title="Sanitarian 4 Scenarios Simulator", page_icon="🔬", layout="wide")
st.markdown("<style>.block-container{padding:0.6rem 1.2rem 0rem 1.2rem;max-width:100%;}header,footer{visibility:hidden;}</style>", unsafe_allow_html=True)

SCENES = {
    "1. โรงอาหารและครัวกลาง": {
        "bg": "#f8fafc", "floor": "#cbd5e1",
        "zones": {
            "ถังขยะเปิดฝา": {"vec": "แมลงวันบ้าน (Housefly)", "clue": "เศษอาหารล้นถังขยะเปิดฝา มีตัวหนอนและแมลงวันหัวเขียวบินตอม", "v_opts": ["แมลงวันบ้าน (Housefly)", "ยุงลายบ้าน", "ปลวกไม้แห้ง"], "san_tip": "แยกขยะเปียกใส่ถุงดำมัดปากให้สนิท และปิดฝาถังขยะมิดชิด", "san_opts": ["มัดปากถุงขยะเปียกและปิดฝาถังให้มิดชิด", "ฉีดพ่นสเปรย์โดยไม่ปิดฝาถังขยะ"], "ctrl": "ไม่ใช้เคมี: ม่านริ้วพลาสติก/กับดักกาว | ใช้เคมี: เหยื่อพิษ Fly Bait ภายนอก", "eval": "ตรวจนับดัชนีแมลงวัน (Fly Grill Index ≤ 10 ตัว)"},
            "กองลังกระดาษ": {"vec": "หนูนอร์เวย์ (Norway Rat)", "clue": "รอยกัดแทะกล่องกระดาษ เม็ดมูลสีดำเรียวยาวหัวท้ายแหลม 1.5 ซม.", "v_opts": ["หนูนอร์เวย์ (Norway Rat)", "แมลงสาบเยอรมัน", "มดเหม็น"], "san_tip": "รื้อกองลังรกชิดผนัง จัดวางวัตถุดิบบนชั้นสูงจากพื้น 15-30 ซม.", "san_opts": ["รื้อกองลัง จัดของขึ้นชั้นสูง 30 ซม. ห่างผนัง", "วางยาเบื่อหนูใต้กองลังกระดาษรกๆ"], "ctrl": "ไม่ใช้เคมี: อุดช่อง < 0.6 ซม. + กรงดัก | ใช้เคมี: เหยื่อพิษในกล่อง Bait Station", "eval": "ตรวจเช็กปริมาณเหยื่อที่พร่องลงและร่องรอยมูลหนูใหม่ใน 7-14 วัน"},
            "อ่างล้างจาน": {"vec": "แมลงสาบเยอรมัน (German Cockroach)", "clue": "คราบไขมันหนา พื้นเปียกแฉะ เม็ดมูลคล้ายพริกไทยป่น และปลอกไข่สีน้ำตาล", "v_opts": ["แมลงสาบเยอรมัน (German Cockroach)", "ยุงก้นปล่อง", "เห็บสุนัข"], "san_tip": "ล้างคราบไขมันในท่อ ซ่อมท่อน้ำรั่ว เช็ดพื้นครัวให้แห้งสนิท", "san_opts": ["ล้างคราบไขมัน ซ่อมน้ำรั่ว และเช็ดพื้นให้แห้ง", "ฉีดสเปรย์ทับคราบไขมันหนาๆ"], "ctrl": "ไม่ใช้เคมี: ฝาท่อกันแมลงย้อนกลับ + กับดักกาว | ใช้เคมี: หยอดเจลตามซอกมุม", "eval": "วางกับดักกาวสำรวจจำนวนแมลงสาบหลังดำเนินการ 7 วัน"}
        }
    },
    "2. ชุมชนและสวนหลังบ้าน": {
        "bg": "#f0fdf4", "floor": "#86efac",
        "zones": {
            "ยางรถยนต์เก่า": {"vec": "ยุงลายบ้าน (Aedes aegypti)", "clue": "มีน้ำฝนขังในร่องยางรถยนต์ พบลูกน้ำยุงดีดตัวขึ้นลงแนวดิ่ง", "v_opts": ["ยุงลายบ้าน (Aedes aegypti)", "ยุงก้นปล่อง", "ริ้นน้ำเค็ม"], "san_tip": "เก็บกวาดเศษภาชนะ คว่ำหรือเจาะรูยางรถยนต์เก่าไม่ให้มีน้ำขัง (หลัก 3 เก็บ)", "san_opts": ["เก็บ/คว่ำยางรถยนต์และเทน้ำขังทิ้งให้แห้ง", "ฉีดพ่นหมอกควันใส่ยางรถยนต์ที่มีน้ำขัง"], "ctrl": "ไม่ใช้เคมี: ปล่อยปลากินลูกน้ำในอ่างบัว | ใช้เคมี: ใส่ทรายทีมีฟอส (Temephos) ในน้ำใช้", "eval": "สำรวจค่าดัชนีลูกน้ำยุงลาย (HI, CI, BI) ให้ลดลงต่ำกว่าเกณฑ์"},
            "คูน้ำขังเน่าเสีย": {"vec": "ยุงรำคาญ (Culex quinquefasciatus)", "clue": "น้ำขังเน่าเสียมีอินทรียสารสูง พบแพไข่ยุงลอยบนผิวน้ำและลูกน้ำท่อหายใจยาว", "v_opts": ["ยุงรำคาญ (Culex quinquefasciatus)", "ยุงลายสวน", "แมลงหวี่ขน"], "san_tip": "ขุดลอกคูคลอง กำจัดวัชพืชและขยะอุดตันทางระบายน้ำให้น้ำไหลเวียนสะดวก", "san_opts": ["ขุดลอกท่อระบายน้ำและกำจัดขยะอุดตันให้น้ำไหล", "เทน้ำมันเครื่องเก่าลงในคูน้ำสาธารณะ"], "ctrl": "ไม่ใช้เคมี: ติดตั้งตะแกรงดักขยะปากท่อ | ใช้เคมี: ใช้สาร Bti หรือ IGR กำจัดลูกน้ำ", "eval": "สุ่มตักสำรวจความหนาแน่นลูกน้ำยุงรำคาญในคูระบายน้ำทุกสัปดาห์"},
            "กองไม้ชื้นและดิน": {"vec": "ปลวกใต้ดิน (Subterranean Termite)", "clue": "พบทางเดินดิน (Mud Tube) ตามท่อนไม้ชื้น ไม้ถูกกัดกินเป็นโพรงตามเสี้ยน", "v_opts": ["ปลวกใต้ดิน (Subterranean Termite)", "มดคันไฟ", "ตัวเรือด"], "san_tip": "เคลื่อนย้ายกองไม้เก่าออกจากตัวบ้าน ปรับพื้นที่ให้โปร่งแสงแดดส่องถึงและลดความชื้น", "san_opts": ["รื้อกองไม้ชื้นออกจากตัวบ้านและลดความชื้นดิน", "ราดน้ำเปล่าใส่กองไม้เพื่อไล่ปลวก"], "ctrl": "ไม่ใช้เคมี: วางตาข่ายสแตนเลสกั้นปลวก | ใช้เคมี: วางสถานีเหยื่อล่อปลวก (Baiting)", "eval": "ตรวจเช็กสถานีเหยื่อและร่องรอยทางเดินดินใหม่ภายใน 30 วัน"}
        }
    },
    "3. หอพักและโรงแรม": {
        "bg": "#fefce8", "floor": "#fde047",
        "zones": {
            "ตะเข็บที่นอน": {"vec": "ตัวเรือด (Bed Bug)", "clue": "พบจุดเลือดสีน้ำตาลแดงบนผ้าปูที่นอน ตัวแมลงแบนรีสีน้ำตาลแดงซ่อนตามตะเข็บ", "v_opts": ["ตัวเรือด (Bed Bug)", "เห็บแข็ง", "เหาโลน"], "san_tip": "ถอดผ้าปูที่นอนซักด้วยน้ำร้อนอุณหภูมิ ≥ 60°C และตากแดดจัด ดูดฝุ่นตามซอกเตียง", "san_opts": ["ซักเครื่องนอนด้วยน้ำร้อน ≥ 60°C และดูดฝุ่นซอกเตียง", "ย้ายที่นอนไปไว้ห้องอื่นเพื่อหนีแมลง"], "ctrl": "ไม่ใช้เคมี: ใช้เครื่องพ่นไอน้ำร้อนจี้ตามตะเข็บเตียง | ใช้เคมี: พ่นสารกลุ่มไพรีทรอยด์ตามรอยแยก", "eval": "ตรวจเช็กรอยกัดใหม่และสำรวจตามตะเข็บที่นอนซ้ำใน 14 วัน"},
            "พรมและมุมห้อง": {"vec": "หมัดแมว/สุนัข (Fleas)", "clue": "พบแมลงขนาดเล็กกระโดดได้ตามพรม มีจุดมูลสีดำเล็กๆ ที่ละลายเป็นสีแดงเมื่อโดนน้ำ", "v_opts": ["หมัดแมว/สุนัข (Fleas)", "แมลงวันผลไม้", "ปลวกไม้แห้ง"], "san_tip": "งดนำสัตว์เลี้ยงเข้าอาคาร ดูดฝุ่นพรมและซอกพื้นทุกวันแล้วนำถุงฝุ่นไปทิ้งมิดชิด", "san_opts": ["ดูดฝุ่นพรมทุกวัน ซักผ้าปู และงดสัตว์เลี้ยงเข้าห้อง", "กวาดพรมเบาๆ โดยไม่ทิ้งเศษฝุ่น"], "ctrl": "ไม่ใช้เคมี: ใช้กับดักแสงไฟล่อหมัด | ใช้เคมี: พ่นสารควบคุมการเจริญเติบโต (IGR) บนพรม", "eval": "ทดสอบเดินสวมถุงเท้าขาวสำรวจการเกาะของหมัดหลังทำ 7 วัน"},
            "ซอกตู้เก็บขนม": {"vec": "มดละเอียด/มดเหม็น (Ants)", "clue": "พบมดเดินเป็นแถวตามขอบผนังไปยังเศษขนมหวาน มีรังซ่อนในรอยแตกกระเบื้อง", "v_opts": ["มดละเอียด/มดเหม็น (Ants)", "ตัวเรือด", "ริ้นฝอยทราย"], "san_tip": "เก็บอาหารและขนมในภาชนะปิดสนิท เช็ดคราบน้ำหวานบนโต๊ะ และอุดรอยแตกตามขอบผนัง", "san_opts": ["เก็บอาหารในภาชนะปิดสนิท เช็ดคราบหวาน และอุดรอยแตก", "ฉีดสเปรย์ไล่มดเฉพาะตรงทางเดินโดยไม่เก็บขนม"], "ctrl": "ไม่ใช้เคมี: หล่อน้ำหรือทาปิโตรเลียมเจลที่ขาตู้ | ใช้เคมี: หยอดเหยื่อเจลกำจัดมด (Ant Gel)", "eval": "สำรวจทางเดินมดและจำนวนมดที่เข้ามาตอมอาหารใน 7 วัน"}
        }
    },
    "4. ฟาร์มปศุสัตว์และชายป่า": {
        "bg": "#fff7ed", "floor": "#fdba74",
        "zones": {
            "คอกสัตว์เลี้ยง": {"vec": "เห็บแข็ง (Hard Tick)", "clue": "พบตัวเบียน 8 ขาเกาะดูดเลือดตามใบหูสัตว์ และพบตัวอ่อนไต่ตามผนังคอก", "v_opts": ["เห็บแข็ง (Hard Tick)", "หมัดหนู", "แมลงวันคอกสัตว์"], "san_tip": "ทำความสะอาดคอกสัตว์ ตัดหญ้ารอบคอกให้สั้นเตียน และอุดรอยแตกตามผนังคอก", "san_opts": ["ทำความสะอาดคอก ตัดหญ้ารอบคอกให้สั้น และอุดรอยแตก", "ปล่อยให้หญ้าขึ้นรกเพื่อเป็นร่มเงาให้สัตว์"], "ctrl": "ไม่ใช้เคมี: แปรงขนตรวจหาเห็บและดึงออกอย่างถูกวิธี | ใช้เคมี: อาบ/หยดยากำจัดเห็บบนตัวสัตว์", "eval": "สุ่มตรวจนับจำนวนเห็บบนตัวสัตว์และตามผนังคอกทุก 2 สัปดาห์"},
            "กองมูลสัตว์ชื้น": {"vec": "แมลงวันคอกสัตว์ (Stable Fly)", "clue": "พบกองมูลสัตว์และฟางเปียกหมักหมม มีตัวเต็มวัยปากแทงดูดเลือดเกาะตามขาโค", "v_opts": ["แมลงวันคอกสัตว์ (Stable Fly)", "ยุงลายบ้าน", "ปลวก"], "san_tip": "เก็บกวาดมูลสัตว์และฟางเปียกไปตากแห้งหรือทำปุ๋ยหมักแบบปิดคลุมทุกวัน", "san_opts": ["เก็บมูลสัตว์และฟางเปียกไปหมักแบบปิดคลุมทุกวัน", "กองมูลสัตว์เปียกทิ้งไว้ข้างคอก"], "ctrl": "ไม่ใช้เคมี: ติดตั้งกับดักแผ่นกาว/กับดักกรวยล่อ | ใช้เคมี: พ่นสารกำจัดแมลงตามผนังโรงเรือน", "eval": "นับจำนวนแมลงวันคอกสัตว์ที่เกาะขาโคเฉลี่ยไม่เกิน 5 ตัวต่อขา"},
            "โพรงไม้และซอกหิน": {"vec": "ริ้นฝอยทราย (Sand Fly)", "clue": "พบแมลงขนาดเล็กมีขนปกคลุมปีก บินกระโดดระยะสั้นๆ ใกล้โพรงไม้ชื้นและกองหิน", "v_opts": ["ริ้นฝอยทราย (Sand Fly)", "ยุงก้นปล่อง", "แมลงสาบอเมริกัน"], "san_tip": "ปรับปรุงภูมิทัศน์ ถางวัชพืช อุดโพรงไม้และซอกหินชื้นใกล้ที่พักอาศัย", "san_opts": ["ถางวัชพืช อุดโพรงไม้และซอกหินชื้นรอบที่พัก", "รดน้ำให้ซอกหินชุ่มชื้นอยู่เสมอ"], "ctrl": "ไม่ใช้เคมี: นอนในมุ้งตาข่ายถี่และสวมเสื้อแขนยาว | ใช้เคมี: พ่นสารเคมีฤทธิ์ตกค้างตามผนังบ้าน", "eval": "วางกับดักแสงไฟสำรวจความชุกชุมของริ้นฝอยทรายหลังปรับปรุงพื้นที่"}
        }
    }
}

if "scene" not in st.session_state:
    st.session_state.scene = "1. โรงอาหารและครัวกลาง"
if "zone" not in st.session_state:
    st.session_state.zone = list(SCENES[st.session_state.scene]["zones"].keys())[0]
if "progress" not in st.session_state:
    st.session_state.progress = {s: {z: 1 for z in SCENES[s]["zones"]} for s in SCENES}
if "score" not in st.session_state:
    st.session_state.score = 0
sc_name = st.session_state.scene
z_names = list(SCENES[sc_name]["zones"].keys())
if st.session_state.zone not in z_names:
    st.session_state.zone = z_names[0]

z = st.session_state.zone
z_data = SCENES[sc_name]["zones"][z]
cur_step = st.session_state.progress[sc_name][z]
is_clean = cur_step >= 4
total_done = sum(1 for s in st.session_state.progress.values() for v in s.values() if v >= 6)

# แถบเลือกสถานการณ์จำลองด้านบนสุด
top_l, top_r = st.columns([2.5, 1])
new_scene = top_l.selectbox("เลือกสถานการณ์จำลอง (4 สถานที่ 12 พาหะนำโรค)", list(SCENES.keys()), index=list(SCENES.keys()).index(sc_name), label_visibility="collapsed")
if new_scene != sc_name:
    st.session_state.scene = new_scene
    st.session_state.zone = list(SCENES[new_scene]["zones"].keys())[0]
    st.rerun()
top_r.markdown(f"<div style='text-align:right;padding-top:6px;'>🏆 <b>คะแนน:</b> <code>{st.session_state.score}</code> | <b>สำเร็จ:</b> <code>{total_done}/12</code></div>", unsafe_allow_html=True)

left_col, right_col = st.columns([1.2, 1], gap="medium")

with left_col:
    bg_c = SCENES[sc_name]["bg"]
    fl_c = SCENES[sc_name]["floor"]
    objs_svg = ""
    xs = [140, 340, 540]
    for idx, zn in enumerate(z_names):
        cx = xs[idx]
        clean_i = st.session_state.progress[sc_name][zn] >= 4
        box_col = "#10b981" if clean_i else "#ef4444"
        pest_svg = "" if clean_i else f'''
          <g><animateTransform attributeName="transform" type="translate" values="0,0; 14,-6; -10,-4; 0,0" dur="{2+idx*0.4}s" repeatCount="indefinite"/>
          <ellipse cx="{cx}" cy="225" rx="14" ry="7" fill="#451a03"/><circle cx="{cx+12}" cy="225" r="4" fill="#1e293b"/>
          <path d="M {cx+15} 222 Q {cx+25} 214 {cx+30} 216 M {cx+15} 228 Q {cx+25} 236 {cx+30} 234" stroke="#451a03" stroke-width="1.5" fill="none"/></g>
        '''
        objs_svg += f'''
          <rect x="{cx-55}" y="145" width="110" height="95" rx="10" fill="#ffffff" stroke="{box_col}" stroke-width="3"/>
          <text x="{cx}" y="172" fill="#0f172a" font-size="12" font-weight="bold" text-anchor="middle">{zn}</text>
          <text x="{cx}" y="192" fill="{box_col}" font-size="11" font-weight="bold" text-anchor="middle">{"✅ สะอาดปลอดภัย" if clean_i else "❗ พบแหล่งเพาะพันธุ์"}</text>
          {pest_svg}
        '''

    sel_idx = z_names.index(z)
    bx = xs[sel_idx]
    svg_html = f'<svg viewBox="0 0 680 285" style="width:100%;border-radius:12px;border:1px solid #cbd5e1;background:{bg_c};"><rect width="680" height="235" fill="{bg_c}"/><rect y="235" width="680" height="50" fill="{fl_c}"/><text x="340" y="32" fill="#0f172a" font-size="15" font-weight="bold" text-anchor="middle">{sc_name}</text>{objs_svg}<polygon points="{bx},138 {bx-10},122 {bx+10},122" fill="#0284c7"/><rect x="{bx-95}" y="94" width="190" height="26" rx="13" fill="#0284c7"/><text x="{bx}" y="111" fill="#ffffff" font-size="11.5" font-weight="bold" text-anchor="middle">กำลังตรวจ: {z}</text></svg>'
    st.markdown(svg_html, unsafe_allow_html=True)

    selected = st.segmented_control("จุดสำรวจ", z_names, default=z, format_func=lambda x: f"✅ {x}" if st.session_state.progress[sc_name][x] >= 6 else f"❗ {x} ({st.session_state.progress[sc_name][x]}/5)", label_visibility="collapsed")
    if selected and selected != z:
        st.session_state.zone = selected
        st.rerun()

    c1, c2, c3 = st.columns(3)
    c1.info(f"**จุดตรวจ:** {z}")
    c2.warning(f"**พาหะ:** {z_data['vec'].split(' ')[0] if cur_step >= 3 else '❓ รอจำแนก'}")
    c3.success(f"**สภาพ:** {'สะอาดปลอดภัย' if is_clean else 'พบจุดเสี่ยง'}")

with right_col:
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
            st.info(f"🔍 **หลักฐาน:** {z_data['clue']}")
            if st.button("บันทึกผลสำรวจ → ไปขั้นที่ 2 ➡️", type="primary", use_container_width=True):
                st.session_state.score += 10
                st.session_state.progress[sc_name][z] = 2
                st.rerun()

        if cur_step == 2:
            st.markdown(f"**ขั้นที่ 2: จำแนกชนิดแมลงและสัตว์ ({z})**")
            st.caption(f"หลักฐาน: {z_data['clue']}")
            v_choice = st.radio("พาหะนำโรคเป้าหมายคือชนิดใด?", z_data["v_opts"])
            if st.button("ยืนยันการจำแนกชนิด ➡️", type="primary", use_container_width=True):
                if v_choice == z_data["vec"]:
                    st.session_state.score += 10
                    st.session_state.progress[sc_name][z] = 3
                    st.rerun()
                else:
                    st.error("❌ ยังไม่ถูกต้อง ลองสังเกตลักษณะร่องรอยอีกครั้ง")

        if cur_step == 3:
            st.markdown(f"**ขั้นที่ 3: ปรับปรุงสุขาภิบาล ({z})**")
            st.success(f"💡 **คำแนะนำ:** {z_data['san_tip']}")
            s_choice = st.radio("เลือกวิธีปรับปรุงสุขาภิบาล:", z_data["san_opts"])
            if st.button("ดำเนินการปรับปรุงสุขาภิบาล ➡️", type="primary", use_container_width=True):
                if s_choice == z_data["san_opts"][0]:
                    st.session_state.score += 15
                    st.session_state.progress[sc_name][z] = 4
                    st.rerun()
                else:
                    st.warning("⚠️ ผิดหลัก! ต้องตัดแหล่งอาหาร น้ำ และที่หลบซ่อนก่อนใช้สารเคมี")

        if cur_step == 4:
            st.markdown(f"**ขั้นที่ 4: จัดการตั้งแต่ 2 วิธีการขึ้นไป ({z})**")
            st.info(z_data["ctrl"])
            if st.button("ดำเนินการควบคุมทั้ง 2 วิธีร่วมกัน ➡️", type="primary", use_container_width=True):
                st.session_state.score += 15
                st.session_state.progress[sc_name][z] = 5
                st.rerun()

        if cur_step == 5:
            st.markdown(f"**ขั้นที่ 5: ติดตามประเมินผล ({z})**")
            st.info(f"📊 **การประเมินผล:** {z_data['eval']}")
            if st.button("ยืนยันการประเมินผล และเสร็จสิ้นจุดนี้ ✅", type="primary", use_container_width=True):
                st.session_state.score += 10
                st.session_state.progress[sc_name][z] = 6
                st.rerun()

        if cur_step >= 6:
            st.success(f"🎉 **{z}** จัดการครบทั้ง 5 ขั้นตอนเรียบร้อยแล้ว!")
            if total_done == 12:
                st.balloons()
                st.markdown(f"#### 🏆 ยินดีด้วย! คุณจัดการครบทุกสถานการณ์ 12 จุด (คะแนนรวม {st.session_state.score} คะแนน)")
                if st.button("🔄 เริ่มภารกิจใหม่ทั้งหมด", use_container_width=True):
                    st.session_state.clear()
                    st.rerun()
            else:
                st.info("👈 เลือกจุดถัดไป หรือเปลี่ยนสถานการณ์ด้านบนเพื่อทำภารกิจต่อ")
