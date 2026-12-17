# Motion logo · Baan Boonthawee (v2, CI ไฟล์ใหม่)

## ไฟล์ใน `export/`
| ไฟล์ | แบบ | ขนาด | ยาว |
|---|---|---|---|
| `BBT-with-font_paper_1920x1080.mp4` | มีฟอนต์ (B แนวตั้ง) พื้นขาวนวล | 1920×1080 60fps | 6 วิ |
| `BBT-with-font_ink_1920x1080.mp4` | มีฟอนต์ พื้นดำ (กลับด้าน) | 1920×1080 60fps | 6 วิ |
| `BBT-no-font_paper_1920x1080.mp4` | ไม่มีฟอนต์ (A แสตมป์) พื้นขาวนวล | 1920×1080 60fps | 4 วิ |
| `BBT-no-font_ink_1920x1080.mp4` | ไม่มีฟอนต์ พื้นดำ | 1920×1080 60fps | 4 วิ |
| `BBT-LineOA_ink_1080x1080.mp4` / `_paper_` | Line OA จัตุรัส, แสตมป์อยู่ในวงกลมครอป | 1080×1080 60fps | 4 วิ |
| `BBT-LineOA_profile_640.png` | รูปโปรไฟล์ Line OA (ภาพนิ่ง) | 640×640 | – |

ไฟล์ MOV พื้นโปร่งใส (ProRes 4444, 37–60 MB) ไม่ได้เก็บใน repo เพราะใหญ่ เรนเดอร์ใหม่ได้ด้วยคำสั่งด้านล่าง

## จังหวะ (มีฟอนต์)
| เวลา | การเคลื่อนไหว | easing |
|---|---|---|
| 0.15–0.8 s | แสตมป์กดลง 122% → 95.5% → 100% | in-out cubic แล้ว out cubic |
| 0.7–1.5 s | ตึกยกขึ้นจากขอบล่าง (clip ในกรอบแสตมป์) | out quint |
| 1.4–2.0 s | หน้าต่าง 3 บาน + ประตูเปิดทีละช่อง ห่าง 0.11 s | out back (overshoot) |
| 2.1–2.5 s | ไฟบานขวาบนกะพริบแล้วติด + แสงฟุ้งที่จางหายจนหมดที่ 3.9 s | keyframe flicker |
| 2.6–3.6 s | BAAN BOONTHAWEE ไล่ช่องไฟเข้ามาจน tracking +140 | out quint |
| 3.15–3.85 s | บ้านบุญทวี ลอยขึ้น | out cubic |
| 3.9 s → | ค้างโลโก้นิ่ง ไม่มีแสงฟุ้งหรือเงาเหลือ | – |

แบบไม่มีฟอนต์ใช้ท่าเดียวกัน จบที่ไฟติด แล้วค้าง (รวม 4 วิ)

## เรนเดอร์ใหม่ (`src/`)
`bbt-motion-logo.html` เป็นหน้าเดียวที่มีทุกแบบ ดูในเบราว์เซอร์ได้ (ปุ่มเล่น, สลับแบบ, สลับพื้น, เลื่อนเวลา)
`template.html` + `logo-parts.json` คือต้นฉบับก่อนใส่ path (ได้จาก PDF หน้า 1 ด้วย `pdftocairo -svg`)

```bash
# args: html  query  out  alpha(0|1)  width  height  frames(60fps)
node render.js $PWD/bbt-motion-logo.html "" out.mp4 0 1920 1080 360                  # มีฟอนต์ พื้นขาว
node render.js $PWD/bbt-motion-logo.html "&v=ink&layout=mark" out.mp4 0 1920 1080 240 # ไม่มีฟอนต์ พื้นดำ
node render.js $PWD/bbt-motion-logo.html "&clear=1" out.mov 1 1920 1080 360          # MOV โปร่งใส
node render.js $PWD/bbt-motion-logo.html "&layout=line&v=ink" out.mp4 0 1080 1080 240 # Line OA
```
query: `layout=full|mark|line`, `v=ink` (พื้นดำ), `clear=1` (โปร่งใส) · ต้องมี Playwright + ffmpeg และต่อเน็ตเพื่อโหลดฟอนต์จาก Google Fonts
