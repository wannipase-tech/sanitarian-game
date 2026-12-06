st.divider()

if cur_step == 1:
    st.subheader(f"ขั้นที่ 1: สำรวจสภาพปัญหา ({z})")
    st.info(f"🔍 **หลักฐานที่ตรวจพบ:** {DATA[z]['clue']}")
    if st.button("บันทึกผลสำรวจ → ไปขั้นที่ 2 (จำแนกชนิด) ➡️", type="primary"):
        st.session_state.score += 10
        st.session_state.steps[z] = 2
        st.rerun()

if cur_step == 2:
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

if cur_step == 3:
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

if cur_step == 4:
    st.subheader(f"ขั้นที่ 4: จัดการโดยใช้ตั้งแต่ 2 วิธีการขึ้นไป ({z})")
    st.write("ผสมผสาน **วิธีไม่ใช้สารเคมี** ร่วมกับ **วิธีใช้สารเคมี** เพื่อควบคุมอย่างยั่งยืน:")
    st.markdown(f"- **1️⃣ วิธีไม่ใช้สารเคมี:** {DATA[z]['ctrl_non']}")
    st.markdown(f"- **2️⃣ วิธีใช้สารเคมี:** {DATA[z]['ctrl_chem']}")
    if st.button("ดำเนินการควบคุมทั้ง 2 วิธีร่วมกัน ➡️", type="primary"):
        st.session_state.score += 15
        st.session_state.steps[z] = 5
        st.rerun()

if cur_step == 5:
    st.subheader(f"ขั้นที่ 5: ติดตามประเมินผล ({z})")
    st.info(f"📊 **แผนการติดตามประเมินผล:** {DATA[z]['eval']}")
    if st.button("ยืนยันการประเมินผล และเสร็จสิ้นจุดนี้ ✅", type="primary"):
        st.session_state.score += 10
        st.session_state.steps[z] = 6
        st.rerun()

if cur_step >= 6:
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
