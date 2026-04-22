# 🛠️ Human-Input Data Logger

Records your actual mouse movement and saves it as a JSON file. That's it.

> *"Why guess numbers when you can just record your actual hand?"*

---

## Why does this exist?

When you write a macro, you can just tell it to move the mouse down 5 pixels every 10ms in a straight line. It works. But it's also a dead giveaway — no human moves their mouse that perfectly.

This tool records **what your hand actually does**. The micro-tremors, the slight curve, the speed that changes naturally as you move. You then take that data and feed it into whatever macro or automation you're building. The result feels human, because it literally is.

## Features

- Records mouse movement in real-time the moment you hold left-click
- Releases and auto-saves everything to a `.json` file when you let go
- Press `BACKSPACE` to instantly delete the last saved file if the movement was bad
- Runs entirely in the terminal — no UI to accidentally click

## How to use

1. Run the script
2. Hold `Left-Click` and move your mouse the way you want to record
3. Release `Left-Click` — data saves automatically
4. If it was bad, press `BACKSPACE` to trash it and try again

## Controls

| Key | Action |
|---|---|
| `Left-Click (Hold)` | Start recording |
| `Left-Click (Release)` | Stop & save to JSON |
| `ESC` | Cancel / clear screen |
| `BACKSPACE` | Delete last saved file |
| `F10` | Exit |

## Output format

Every recording creates a file like `mouse_telemetry_20260422_090510.json`:

```json
{
    "generated_at": "20260422_090510",
    "data_points": 4,
    "curve_data": [
        [0.0, 0, 0],
        [0.15, -1, 5],
        [0.22, 2, 8],
        [0.40, 0, 10]
    ]
}
```

Each entry is `[elapsed_time, delta_x, delta_y]`.

**How to read delta_x and delta_y:**
- `delta_x` = how far the mouse moved **left or right** since the last point
  - Positive (+) = moved **right**
  - Negative (-) = moved **left**
- `delta_y` = how far the mouse moved **up or down** since the last point
  - Positive (+) = moved **down**
  - Negative (-) = moved **up**

Example: `[0.15, -1, 5]` means:
> *"At 0.15 seconds, the mouse moved 1 pixel to the left and 5 pixels down."*

## What can you do with this data?

Anything that needs realistic mouse movement. A few examples:

- **Game macros** — feed the curve into a recoil macro so it mimics your actual hand compensation instead of moving in a robotic straight line
- **RPA / office automation** — if you're automating repetitive clicks and drags in software, using human-recorded paths makes the automation harder for systems to flag
- **Bot detection bypass** — most detection systems flag perfectly linear mouse movement. Human-recorded data doesn't trigger that


---

## Tech

- Python 3
- `pynput` for mouse and keyboard hooks
- `json` + `datetime` for saving

---

*If it works, it works.* 🌿

---

<br>

# (Thai Version)

**🛠️ ตัวบันทึกข้อมูลเมาส์ (Human-Input Data Logger)**

> *"จะมานั่งเดาตัวเลขทำไม ในเมื่อขยับมือแล้วให้มันจดเองได้เลย?"*

---

## ทำมาทำไม?

ตอนเขียนมาโคร เราสั่งให้มันเลื่อนเมาส์ลงตรงๆ ได้อยู่แล้ว แต่ปัญหาคือมันดูเป็นหุ่นยนต์ชัดๆ ไม่มีมนุษย์คนไหนขยับเมาส์ตรงเป๊ะๆ ด้วยความเร็วคงที่ได้ขนาดนั้น ระบบป้องกัน (Anti-Cheat) หรือ Bot Detection รู้ทันทีว่ามันไม่ใช่คน

เลยทำโปรแกรมนี้ขึ้นมาให้มันบันทึก **การขยับมือของเราจริงๆ** แทน ซึ่งมันจะมีความสั่นนิดๆ โค้งนิดๆ ความเร็วที่ไม่คงที่ แบบที่มือคนขยับ จากนั้นค่อยเอาข้อมูลนั้นไปใส่ในมาโครหรือโปรแกรมอัตโนมัติที่เราทำอีกที

## ฟีเจอร์

- บันทึกการเคลื่อนไหวเมาส์ทันทีที่กดคลิกซ้ายค้าง
- ปล่อยคลิกซ้าย → เซฟลงไฟล์ `.json` อัตโนมัติ ไม่ต้องก๊อปวางเอง
- กด `BACKSPACE` เพื่อลบไฟล์ล่าสุดทิ้ง ถ้าเมาส์เบี้ยวหรือลากผิด
- รันในเทอร์มินัลจอดำ ไม่มีหน้าต่างให้เผลอกดพลาด

## วิธีใช้

1. รันสคริปต์
2. กดคลิกซ้ายค้างไว้ แล้วลากเมาส์ตามที่ต้องการ
3. ปล่อยคลิกซ้าย — ไฟล์เซฟให้อัตโนมัติ
4. ถ้าลากพลาด กด `BACKSPACE` เพื่อลบทิ้งแล้วทำใหม่

## ปุ่มควบคุม

| ปุ่ม | ทำอะไร |
|---|---|
| `คลิกซ้ายค้าง` | เริ่มบันทึก |
| `ปล่อยคลิกซ้าย` | หยุด + เซฟไฟล์ |
| `ESC` | ยกเลิก / เคลียร์หน้าจอ |
| `BACKSPACE` | ลบไฟล์ล่าสุดทิ้ง |
| `F10` | ปิดโปรแกรม |

## รูปแบบข้อมูลที่ได้ (Output format)

ทุกครั้งที่บันทึก โปรแกรมจะสร้างไฟล์ขึ้นมา เช่น `mouse_telemetry_20260422_090510.json`:

```json
{
    "generated_at": "20260422_090510",
    "data_points": 4,
    "curve_data": [
        [0.0, 0, 0],
        [0.15, -1, 5],
        [0.22, 2, 8],
        [0.40, 0, 10]
    ]
}
```

ตัวเลขในลิสต์คือ `[เวลาที่ผ่านไป, ระยะเมาส์แกน X, ระยะเมาส์แกน Y]`

**อ่านค่า X กับ Y ยังไง?**
- `แกน X` = เมาส์ขยับ **ซ้าย-ขวา** ไปเท่าไหร่จากจุดก่อนหน้า
  - ค่าบวก (+) = ขยับไป **ขวา**
  - ค่าลบ (-) = ขยับไป **ซ้าย**
- `แกน Y` = เมาส์ขยับ **ขึ้น-ลง** ไปเท่าไหร่จากจุดก่อนหน้า
  - ค่าบวก (+) = ขยับ **ลง**
  - ค่าลบ (-) = ขยับ **ขึ้น**

ตัวอย่าง: `[0.15, -1, 5]` แปลว่า:
> *"ที่วินาทีที่ 0.15 เมาส์ขยับไปซ้าย 1 พิกเซล และลง 5 พิกเซล"*

## เอาข้อมูลที่ได้ไปใช้อะไรได้บ้าง?

อะไรก็ได้ที่ต้องการจำลองการขยับเมาส์แบบมนุษย์ ยกตัวอย่างเช่น:

- **มาโครเกม** — เอา curve ไปใส่ในมาโครคุมปืน แทนที่จะให้มันดึงลงตรงๆ แบบหุ่นยนต์ มันจะดึงเหมือนมือคนจริงๆ แทน
- **งาน Office อัตโนมัติ** — ถ้าเขียนสคริปต์ให้คอมทำงานแทนเรา (กดปุ่ม คลิกโน่นนี่ ลากไฟล์) การใช้ข้อมูลเมาส์จริงๆ จะทำให้ระบบป้องกันตรวจจับได้ยากขึ้น
- **Bypass Bot Detection** — ระบบส่วนใหญ่ดักจับเมาส์ที่เลื่อนตรงเป๊ะ ข้อมูลที่อัดจากมือคนจริงจะไม่ trigger ตรงนั้น

---

*If my code works, please don't ask me how. I'm just as surprised as you are.* 🌿
