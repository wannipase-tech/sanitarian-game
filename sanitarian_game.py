import random
import time

class SanitarianGame:
    def __init__(self):
        self.budget = 1000
        self.turns = 6
        self.risk_level = 65  # เริ่มต้นที่ 65% (ต้องลดให้ต่ำกว่า 20% เพื่อชนะ)
        self.zones = {
            "1": {
                "name": "แหล่งน้ำขังหลังบ้าน (เสี่ยงยุงลาย)",
                "risk": 25,
                "solved": False,
                "options": {
                    "1": ("คว่ำภาชนะและขัดล้าง (กำจัดแหล่งเพาะพันธุ์ถาวร)", 100, 25),
                    "2": ("พ่นสารเคมีกำจัดยุงตัวเต็มวัย (ลดเสี่ยงชั่วคราว)", 250, 15),
                }
            },
            "2": {
                "name": "กองขยะและเศษอาหารเปิดทิ้ง (เสี่ยงหนูและแมลงวัน)",
                "risk": 25,
                "solved": False,
                "options": {
                    "1": ("คัดแยกขยะและจัดหาถังขยะแบบมีฝาปิดมิดชิด", 200, 25),
                    "2": ("วางกับดักและเหยื่อพิษกำจัดหนู", 150, 12),
                }
            },
            "3": {
                "name": "ท่อระบายน้ำและห้องครัวที่อับชื้น (เสี่ยงแมลงสาบ)",
                "risk": 15,
                "solved": False,
                "options": {
                    "1": ("ทำความสะอาดท่อและอุดรอยแตกตามผนัง", 150, 15),
                    "2": ("ฉีดสเปรย์กำจัดแมลงตามซอกมุม", 100, 8),
                }
            }
        }

    def show_status(self):
        print("\n" + "="*50)
        print(f"💰 งบประมาณคงเหลือ: {self.budget} บาท | ⏳ เทิร์นที่เหลือ: {self.turns}")
        print(f"⚠️ ระดับความเสี่ยงโรคในชุมชน: {self.risk_level}% (เป้าหมาย: ต่ำกว่า 20%)")
        print("="*50)

    def random_event(self):
        if random.random() < 0.4:  # โอกาส 40% เกิดเหตุการณ์สุ่ม
            events = [
                ("🌧️ ฝนตกหนัก! เกิดน้ำขังเพิ่มในชุมชน", 10),
                ("🗑️ มีคนลักลอบทิ้งขยะเพิ่มบริเวณตลาด", 8),
                ("☀️ แดดจัด ช่วยลดความชื้นในพื้นที่", -5)
            ]
            event_text, risk_change = random.choice(events)
            self.risk_level = max(0, min(100, self.risk_level + risk_change))
            print(f"\n[เหตุการณ์ไม่คาดฝัน] {event_text} (ความเสี่ยง {risk_change:+d}%)")

    def play(self):
        print("=== ยินดีต้อนรับสู่ภารกิจ: นักสุขาภิบาลพิทักษ์ชุมชน ===")
        print("หน้าที่ของคุณคือสำรวจจุดเสี่ยงและเลือกมาตรการควบคุมพาหะนำโรคให้ทันเวลา!")

        while self.turns > 0 and self.risk_level > 0:
            self.show_status()

            if self.risk_level < 20:
                print("\n🎉 ยินดีด้วย! คุณควบคุมโรคได้สำเร็จ ชุมชนปลอดภัยแล้ว!")
                return

            print("\nเลือกพื้นที่ที่ต้องการลงตรวจและจัดการ:")
            for key, zone in self.zones.items():
                status = "✅ จัดการแล้ว" if zone["solved"] else f"❗ ความเสี่ยงจุดนี้: {zone['risk']}%"
                print(f"  [{key}] {zone['name']} -> {status}")
            print("  [0] จบการทำงานในเทิร์นนี้ (ข้าม)")

            choice = input("\nเลือกหมายเลขพื้นที่: ").strip()

            if choice == "0":
                print("คุณเลือกข้ามเทิร์นเพื่อประเมินสถานการณ์...")
            elif choice in self.zones:
                zone = self.zones[choice]
                if zone["solved"]:
                    print("พื้นที่นี้ได้รับการแก้ไขเรียบร้อยแล้ว กรุณาเลือกจุดอื่น")
                    continue

                print(f"\n--- มาตรการสำหรับ: {zone['name']} ---")
                for opt_key, (desc, cost, reduction) in zone["options"].items():
                    print(f"  [{opt_key}] {desc} | ค่าใช้จ่าย: {cost} บาท | ลดเสี่ยง: -{reduction}%")

                act = input("เลือกมาตรการ (หรือกด Enter เพื่อยกเลิก): ").strip()
                if act in zone["options"]:
                    desc, cost, reduction = zone["options"][act]
                    if self.budget >= cost:
                        self.budget -= cost
                        self.risk_level = max(0, self.risk_level - reduction)
                        zone["risk"] = max(0, zone["risk"] - reduction)
                        if zone["risk"] == 0:
                            zone["solved"] = True
                        print(f"\n✔️ ดำเนินการ '{desc}' สำเร็จ! ลดความเสี่ยงได้ {reduction}%")
                    else:
                        print("\n❌ งบประมาณไม่เพียงพอ!")
                        continue
                else:
                    continue
            else:
                print("❌ กรุณาเลือกหมายเลขให้ถูกต้อง")
                continue

            self.turns -= 1
            time.sleep(1)
            if self.turns > 0 and self.risk_level >= 20:
                self.random_event()

        # สรุปผลเมื่อหมดเทิร์น
        self.show_status()
        if self.risk_level < 20:
            print("\n🎉 ภารกิจสำเร็จ! คุณสามารถลดความเสี่ยงโรคให้อยู่ในเกณฑ์ปลอดภัยได้ทันเวลา")
        else:
            print("\n💀 ภารกิจล้มเหลว! ระดับความเสี่ยงโรคยังสูงเกินไป เกิดการระบาดในชุมชน")

if __name__ == "__main__":
    game = SanitarianGame()
    game.play()
