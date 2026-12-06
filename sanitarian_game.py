    t2.markdown(f"**คะแนน:** `{st.session_state.score}` | **สำเร็จ:** `{done_zones}/3`")

    step_names = ["1.สำรวจ", "2.จำแนก", "3.สุขาภิบาล", "4.≥2วิธี", "5.ประเมิน"]
    scols = st.columns(5)
    for idx, name in enumerate(step_names):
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

        if cur_step == 2:
            st.markdown(f"**ขั้นที่ 2: จำแนกชนิดแมลงและสัตว์ ({z})**")
            st.caption(f"หลักฐาน: {DATA[z]['clue']}")
            v_choice = st.radio("พาหะนำโรคเป้าหมายคือชนิดใด?", DATA[z]["v_opts"])
            if st.button("ยืนยันการจำแนกชนิด ➡️", type="primary", use_container_width=True):
                if v_choice == DATA[z]["vector"]:
                    st.session_state.score += 10
                    st.session_state.steps[z] = 3
                    st.rerun()
                else:
                    st.error("❌ ยังไม่ถูกต้อง ลองสังเกตรูปร่างสัตว์และร่องรอยอีกครั้ง")

        if cur_step == 3:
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

        if cur_step == 4:
            st.markdown(f"**ขั้นที่ 4: จัดการตั้งแต่ 2 วิธีการขึ้นไป ({z})**")
            st.markdown(f"- **1️⃣ ไม่ใช้สารเคมี:** {DATA[z]['ctrl_non']}")
            st.markdown(f"- **2️⃣ ใช้สารเคมี:** {DATA[z]['ctrl_chem']}")
            if st.button("ดำเนินการควบคุมทั้ง 2 วิธีร่วมกัน ➡️", type="primary", use_container_width=True):
                st.session_state.score += 15
                st.session_state.steps[z] = 5
                st.rerun()

        if cur_step == 5:
            st.markdown(f"**ขั้นที่ 5: ติดตามประเมินผล ({z})**")
            st.info(f"📊 **การประเมินผล:** {DATA[z]['eval']}")
            if st.button("ยืนยันการประเมินผล และเสร็จสิ้นจุดนี้ ✅", type="primary", use_container_width=True):
                st.session_state.score += 10
                st.session_state.steps[z] = 6
                st.rerun()

        if cur_step >= 6:
            st.success(f"🎉 **{z}** จัดการครบทั้ง 5 ขั้นตอนเรียบร้อยแล้ว!")
            if done_zones == 3:
                st.balloons()
                st.markdown(f"#### 🏆 ภารกิจสำเร็จสมบูรณ์! (คะแนนรวม {st.session_state.score} คะแนน)")
                if st.button("🔄 เริ่มภารกิจใหม่อีกครั้ง", use_container_width=True):
                    for k in list(st.session_state.keys()):
                        del st.session_state[k]
                    st.rerun()
            else:
                st.info("👈 คลิกเลือกจุดถัดไปที่ปุ่มใต้ภาพห้องครัวด้านซ้ายมือ")
