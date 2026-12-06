import streamlit as st

st.set_page_config(page_title="สำรวจสุขาภิบาลห้องครัว", page_icon="🔬", layout="centered")

if "zone" not in st.session_state:
    st.session_state.zone = "ถังขยะเปิดฝา"
if "clean" not in st.session_state:
    st.session_state.clean = {"ถังขยะเปิดฝา": False, "กองลังกระดาษ": False, "อ่างล้างจาน": False}

INFO = {
    "ถังขยะเปิดฝา": {
        "vector": "แมลงวันบ้าน",
        "env_bad": "เศษอาหารล้นถังและฝาเปิดค้าง",
        "env_good": "คัดแยกขยะมัดปากถุงและปิดฝาถังมิดชิด",
        "how": "แยกขยะเปียกใส่ถุงดำมัดปากให้สนิท ปิดฝาถังขยะมิดชิด และล้างพื้นที่ไม่ให้เกิดกลิ่น"
    },
    "กองลังกระดาษ": {
        "vector": "หนูนอร์เวย์ / หนูท้องขาว",
        "env_bad": "วางกองลังชิดผนัง พบรอยแทะและเม็ดมูลหนู",
        "env_good": "รื้อกองลัง จัดของขึ้นชั้นสูง 30 ซม. ห่างผนัง",
        "how": "ทำลายแหล่งหลบซ่อนโดยรื้อกองลังรกชิดผนัง จัดวางวัตถุดิบบนชั้นสูงจากพื้น 15-30 ซม."
    },
    "อ่างล้างจาน": {
        "vector": "แมลงสาบ",
        "env_bad": "มีน้ำขัง คราบไขมัน และเศษอาหารในอ่าง",
        "env_good": "ล้างคราบไขมัน ซ่อมน้ำรั่ว และเช็ดพื้นให้แห้ง",
        "how": "ตัดแหล่งน้ำและคราบไขมัน ล้างทำความสะอาดท่อและเช็ดพื้นห้องครัวให้แห้งสนิท"
    }
}

z = st.session_state.zone
is_clean = st.session_state.clean[z]

# สร้างภาพ SVG ห้องครัวตามสถานะจริง
trash_svg = f'''
  <g>
    <polygon points="105,165 175,165 167,265 113,265" fill="#2563eb" stroke="#1d4ed8" stroke-width="2"/>
    {"" if is_clean else '<ellipse cx="140" cy="165" rx="33" ry="9" fill="#f59e0b"/><circle cx="125" cy="140" r="3" fill="#1e293b"/><circle cx="155" cy="135" r="3" fill="#1e293b"/><circle cx="140" cy="125" r="3" fill="#1e293b"/>'}
    <rect x="{103 if is_clean else 35}" y="{157 if is_clean else 155}" width="74" height="8" rx="4" fill="#1d4ed8" transform="rotate({0 if is_clean else -22} 103 157)"/>
  </g>
'''

boxes_svg = f'''
  <g>
    <rect x="275" y="{165 if is_clean else 185}" width="85" height="75" fill="#d9b38c" stroke="#b08968" stroke-width="2"/>
    <rect x="290" y="{115 if is_clean else 135}" width="65" height="50" fill="#e6ccb2" stroke="#b08968" stroke-width="2"/>
    {"" if is_clean else '<ellipse cx="265" cy="255" rx="18" ry="8" fill="#64748b"/><circle cx="280" cy="253" r="6" fill="#64748b"/><path d="M247 255 Q225 248 218 258" stroke="#fda4af" stroke-width="2.5" fill="none"/><ellipse cx="235" cy="264" rx="4" ry="2" fill="#1e293b"/><ellipse cx="248" cy="266" rx="4" ry="2" fill="#1e293b"/>'}
  </g>
'''

sink_svg = f'''
  <g>
    <rect x="435" y="160" width="165" height="10" fill="#cbd5e1" stroke="#94a3b8" stroke-width="2"/>
    <rect x="445" y="170" width="145" height="45" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/>
    <rect x="445" y="215" width="8" height="50" fill="#94a3b8"/><rect x="582" y="215" width="8" height="50" fill="#94a3b8"/>
    <path d="M518 160 L518 120 Q518 105 535 105 Q550 105 550 120" stroke="#64748b" stroke-width="5" fill="none"/>
    {"" if is_clean else '<rect x="450" y="185" width="135" height="25" fill="#84a98c" opacity="0.6"/><ellipse cx="475" cy="175" rx="10" ry="5" fill="#7c2d12"/><ellipse cx="545" cy="255" rx="10" ry="5" fill="#7c2d12"/>'}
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
  <text x="{badge_x}" y="99" fill="#0f172a" font-size="11.5" font-weight="bold" text-anchor="middle">{z} • {INFO[z]['vector']}</text>
</svg>
"""

st.markdown(svg_scene, unsafe_allow_html=True)
st.write("")

# แถบข้อมูล 3 คอลัมน์เหมือนในภาพตัวอย่าง
c1, c2, c3 = st.columns(3)
c1.caption("จุดตรวจพบ")
c1.markdown(f"**{z}**")
c2.caption("สัตว์พาหะ")
c2.markdown(f"**{INFO[z]['vector']}**")
c3.caption("สภาพแวดล้อม")
c3.markdown(f"**{INFO[z]['env_good'] if is_clean else INFO[z]['env_bad']}**")

st.divider()

# ปุ่มเลือกจุดสำรวจ
st.write("**เลือกจุดสำรวจ**")
selected = st.segmented_control(
    "เลือกจุดสำรวจ",
    ["ถังขยะเปิดฝา", "กองลังกระดาษ", "อ่างล้างจาน"],
    default=z,
    label_visibility="collapsed"
)
if selected and selected != z:
    st.session_state.zone = selected
    st.rerun()

st.write("")

# สวิตช์เปิด-ปิด ปรับปรุงสุขาภิบาล
toggled = st.toggle("**ปรับปรุงสุขาภิบาล**", value=is_clean)
if toggled != is_clean:
    st.session_state.clean[z] = toggled
    st.rerun()

if toggled:
    st.success(f"✅ **ดำเนินการสุขาภิบาลเรียบร้อย:** {INFO[z]['how']}")
else:
    st.info(f"💡 **แนวทางปรับปรุงสุขาภิบาล:** {INFO[z]['how']}")
