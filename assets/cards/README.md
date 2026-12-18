# Custom Tarot Card Pack Guide (Phase 3 Ready)

โฟลเดอร์นี้เตรียมไว้สำหรับวางภาพไพ่ทาโรต์ที่สร้างเองในอนาคต (เช่น ภาพที่เจนจาก Gemini) โดยตัวแอป [`index.html`](../../index.html) จะวาดลายเส้น **inline SVG** อัตโนมัติหากยังไม่มีภาพใน `window.CUSTOM_CARD_ART`

## คำแนะนำตอนสร้างภาพไพ่
- **สัดส่วนภาพ:** `2:3` (แนวตั้ง ใกล้เคียงไพ่ทาโรต์มาตรฐาน)
- **ห้ามใส่ตัวหนังสือ/เลข/กรอบในภาพ:** ระบุ `"no text, no letters, no numbers, no borders, full-bleed illustration"` เพื่อให้ HTML/CSS วาดกรอบทอง เลขโรมัน และชื่อไพ่ทับอย่างสม่ำเสมอ
- **ขนาดแนะนำเมื่อแพ็กเป็น Single HTML:** ย่อเป็น `~420×630 px` และบีบเป็น **WebP** (~40–80 KB/ใบ)

## กติกา Key / ชื่อไฟล์ที่รองรับ

| Key ใน `window.CUSTOM_CARD_ART` | ชื่อไฟล์ตัวอย่าง | ความหมาย |
| :--- | :--- | :--- |
| `back` | `back.webp` | หลังไพ่ (Card Back) |
| `00` – `21` | `00_fool.webp` … `21_world.webp` | Major Arcana 22 ใบ (0 The Fool ถึง XXI The World) |
| `22` – `35` | `22_ace_wands.webp` … `35_king_wands.webp` | Minor Arcana: Wands (14 ใบ) |
| `36` – `49` | `36_ace_cups.webp` … `49_king_cups.webp` | Minor Arcana: Cups (14 ใบ) |
| `50` – `63` | `50_ace_swords.webp` … `63_king_swords.webp` | Minor Arcana: Swords (14 ใบ) |
| `64` – `77` | `64_ace_pentacles.webp` … `77_king_pentacles.webp` | Minor Arcana: Pentacles (14 ใบ) |
| `suit_wands`, `suit_cups`, `suit_swords`, `suit_pentacles` | `suits/wands.webp` … | *(ทางเลือก Hybrid)* ภาพพื้นหลังประจำชุดทั้ง 4 ธาตุ สำหรับซ้อนกับเลข/ชื่อไพ่ของ Minor Arcana โดยไม่ต้องเจนครบ 56 ใบ |

> **ตัวอย่าง (Hybrid 27 รูป):** เจนเฉพาะ `back` + `00`–`21` (22 ใบ) + `suit_*` (4 ใบ) ก็จะได้สำรับที่สวยครบ 78 ใบ โดยไฟล์ HTML ยังเบา (~2–3 MB)
