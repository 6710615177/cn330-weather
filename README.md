# 🌤️ weather — ดูสภาพอากาศแบบอ่านง่ายจาก Command Line

CLI ภาษา Python ที่ดึงข้อมูล real-time จาก [OpenWeatherMap API](https://openweathermap.org/api)
แล้วสรุปให้เป็น **ภาษาคน (ภาษาไทย)** แทนการโยนตัวเลขดิบ ๆ ให้ผู้ใช้
เช่น บอกว่าอากาศ "ร้อนจัด" หรือ "เย็นสบาย", เปรียบเทียบหลายเมืองในคำสั่งเดียว
และบอกว่าวันไหนควรพกร่ม

> งานกลุ่ม CN330 — G01: Command Line Application

## สารบัญ

- [ฟีเจอร์](#ฟีเจอร์)
- [ขอ API key](#ขอ-api-key)
- [ติดตั้งและรันบนเครื่อง](#ติดตั้งและรันบนเครื่อง)
- [รันด้วย Docker](#รันด้วย-docker)
- [วิธีใช้งาน](#วิธีใช้งาน)
- [โครงสร้างโปรเจกต์](#โครงสร้างโปรเจกต์)
- [การทดสอบ](#การทดสอบ)
- [การทำงานร่วมกันด้วย Git (GitHub flow)](#การทำงานร่วมกันด้วย-git-github-flow)
- [ผู้จัดทำ](#ผู้จัดทำ)

## ฟีเจอร์

| คำสั่ง | ทำอะไร | ผู้รับผิดชอบ |
|---|---|---|
| `weather help [คำสั่ง]` | แสดงคำสั่งทั้งหมด หรือวิธีใช้ของคำสั่งนั้น | ทุกคน |
| `weather list` | แสดงประเภทข้อมูลที่ให้บริการ: `current`, `forecast` | ทุกคน |
| `weather now <เมือง...>` | อากาศตอนนี้ อุณหภูมิ ความรู้สึก ความชื้น ลม สรุปเป็นภาษาคน และ **เปรียบเทียบหลายเมือง** ในคำสั่งเดียว | คนที่ 1 |
| `weather forecast <เมือง> --days N` | พยากรณ์ล่วงหน้า 1-5 วัน สรุปเป็น **รายวัน** และ **แนะนำว่าควรพกร่มไหม** | คนที่ 2 |

ทุกคำสั่งที่แสดงอุณหภูมิรองรับ `--units metric` (°C, ค่าเริ่มต้น) หรือ `--units imperial` (°F)

## ขอ API key

1. สมัครบัญชีฟรีที่ <https://home.openweathermap.org/users/sign_up>
2. ไปที่หน้า [API keys](https://home.openweathermap.org/api_keys) แล้วคัดลอก key
3. คัดลอกไฟล์ตัวอย่าง `.env.example` เป็น `.env` แล้วใส่ key

   ```bash
   cp .env.example .env          # Windows PowerShell: Copy-Item .env.example .env
   ```

   ```dotenv
   OPENWEATHER_API_KEY=ใส่_key_ของคุณ
   ```

> ⚠️ key ที่สมัครใหม่อาจต้องรอ 1-2 ชั่วโมงก่อนใช้งานได้ (ระหว่างนั้นจะได้ข้อความ "API key ไม่ถูกต้อง")
> ห้าม commit ไฟล์ `.env` ขึ้น GitHub — ไฟล์นี้อยู่ใน `.gitignore` แล้ว

โปรเจกต์นี้ใช้เฉพาะ endpoint ที่ใช้กับ key ฟรีได้: Geocoding API, Current Weather API และ 5 Day / 3 Hour Forecast API

## ติดตั้งและรันบนเครื่อง

ต้องมี Python 3.10 ขึ้นไป

```bash
git clone <URL ของ repo กลุ่ม>
cd <ชื่อ repo>

python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate

pip install -r requirements.txt
pip install -e .            # ติดตั้งให้เรียกคำสั่ง `weather` ได้ตรง ๆ

weather help
```

ถ้าไม่ต้องการติดตั้ง ใช้ `python -m weather_cli <คำสั่ง>` แทน `weather <คำสั่ง>` ได้

## รันด้วย Docker

ต้องมี [Docker](https://docs.docker.com/get-docker/) และสร้างไฟล์ `.env` ตามหัวข้อ [ขอ API key](#ขอ-api-key) ก่อน

```bash
docker compose build
docker compose run --rm weather list
docker compose run --rm weather now Bangkok Chiang-Mai
docker compose run --rm weather forecast Chiang-Mai --days 3
```

หรือใช้ `docker` อย่างเดียว:

```bash
docker build -t cn330-weather .
docker run --rm --env-file .env cn330-weather now Bangkok
```

## สร้างไฟล์ weather.exe (Windows)

ทำไฟล์ `.exe` ไฟล์เดียวที่ส่งให้คนอื่นใช้ได้โดยไม่ต้องติดตั้ง Python

```powershell
pip install pyinstaller
pyinstaller --noconfirm --onefile --console --name weather --paths . --collect-submodules weather_cli weather_cli/__main__.py
```

ได้ไฟล์ที่ `dist\weather.exe` — วางไฟล์ `.env` (ที่มี API key) ไว้ในโฟลเดอร์เดียวกับ `weather.exe` แล้วรันผ่าน PowerShell:

```powershell
.\weather.exe now Bangkok Chiang-Mai
.\weather.exe forecast Chiang-Mai --days 3
```

> เป็นโปรแกรม command line ต้องรันใน PowerShell/Command Prompt
> ถ้าดับเบิลคลิกจะแสดงวิธีใช้แล้วรอให้กด Enter

## วิธีใช้งาน

### `weather list`

```text
$ weather list
ประเภทข้อมูลที่ให้บริการ (ข้อมูลจาก OpenWeatherMap)

┌──────────┬───────────────────────────────────────────────┬───────────────────────────────┐
│ ประเภท   │ รายละเอียด                                    │ คำสั่ง                          │
├──────────┼───────────────────────────────────────────────┼───────────────────────────────┤
│ current  │ อากาศปัจจุบัน: อุณหภูมิ ความรู้สึก ความชื้น ลม ... │ weather now <เมือง> [<เมือง> ...] │
│ forecast │ พยากรณ์ล่วงหน้ารายวัน 1-5 วัน ...                │ weather forecast <เมือง> --days N │
└──────────┴───────────────────────────────────────────────┴───────────────────────────────┘
```

### `weather now` — อากาศตอนนี้ (คนที่ 1)

ใส่ได้หลายเมือง ชื่อเมืองที่มีช่องว่างให้ใช้ `-` แทน (เช่น `Chiang-Mai`) หรือใส่เครื่องหมายคำพูด (`"Chiang Mai"`)

```text
$ weather now Bangkok Chiang-Mai
⛅ กรุงเทพมหานคร ตอนนี้เมฆกระจาย อุณหภูมิ 33°C (รู้สึกเหมือน 39°C) อากาศร้อนจัด ความชื้น 70% ค่อนข้างชื้น ลม 11 กม./ชม.
🌧️ เชียงใหม่ ตอนนี้ฝนเล็กน้อย อุณหภูมิ 24°C (รู้สึกเหมือน 24°C) อากาศเย็นสบาย ความชื้น 45% กำลังสบาย ลม 4 กม./ชม.

┌──────────────┬────────┬────────────┬──────────┬───────────┐
│ เมือง          │ อุณหภูมิ │ รู้สึกเหมือน │ ความชื้น │ สภาพอากาศ │
├──────────────┼────────┼────────────┼──────────┼───────────┤
│ กรุงเทพมหานคร │ 33°C   │ 39°C       │ 70%      │ เมฆกระจาย │
│ เชียงใหม่       │ 24°C   │ 24°C       │ 45%      │ ฝนเล็กน้อย  │
└──────────────┴────────┴────────────┴──────────┴───────────┘

🔥 ร้อนที่สุด: กรุงเทพมหานคร (รู้สึกเหมือน 39°C)
🧊 เย็นที่สุด: เชียงใหม่ (รู้สึกเหมือน 24°C)
💧 อากาศแห้งที่สุด: เชียงใหม่ (ความชื้น 45%)
🌧️ ตอนนี้ฝนตกที่: เชียงใหม่
```

### `weather forecast` — พยากรณ์ล่วงหน้า (คนที่ 2)

| ตัวเลือก | ความหมาย | ค่าเริ่มต้น |
|---|---|---|
| `-d`, `--days N` | จำนวนวัน (1-5) | 3 |
| `-u`, `--units` | `metric` (°C) หรือ `imperial` (°F) | `metric` |

```text
$ weather forecast Chiang-Mai --days 3
📅 พยากรณ์อากาศ เชียงใหม่ ล่วงหน้า 3 วัน

┌────────────────┬─────────────┬─────────┬──────────────┬──────────┐
│ วัน             │ อุณหภูมิ      │ โอกาสฝน │ สภาพอากาศ    │ พกร่ม?    │
├────────────────┼─────────────┼─────────┼──────────────┼──────────┤
│ เสาร์ 28 พ.ย.   │ 29°C - 35°C │ 0%      │ ท้องฟ้าแจ่มใส │ ไม่ต้อง   │
│ อาทิตย์ 29 พ.ย. │ 28°C - 32°C │ 80%     │ ฝนปานกลาง    │ พกแน่นอน │
│ จันทร์ 30 พ.ย.  │ 27°C - 29°C │ 35%     │ เมฆมาก       │ พกไว้ก็ดี │
└────────────────┴─────────────┴─────────┴──────────────┴──────────┘

• เสาร์ 28 พ.ย.: 😎 ไม่ต้องพกร่ม
• อาทิตย์ 29 พ.ย.: ☔ ควรพกร่มแน่นอน ฝนมีโอกาสตกสูง
• จันทร์ 30 พ.ย.: 🌂 พกร่มติดตัวไว้ก็ดี อาจมีฝน

ภาพรวม 3 วัน: ควรพกร่มในวันอาทิตย์, จันทร์ — วันที่ร้อนสุดคือวันเสาร์
```

เกณฑ์แนะนำการพกร่ม: โอกาสฝน ≥ 60% หรือฝนรวม ≥ 5 มม. → *พกแน่นอน*,
โอกาสฝน ≥ 30% หรือสภาพอากาศหลักเป็นฝน → *พกไว้ก็ดี*, นอกนั้น → *ไม่ต้อง*

### ข้อความผิดพลาด

| สถานการณ์ | ผลลัพธ์ |
|---|---|
| ไม่ได้ตั้ง API key | `❌ ไม่พบ API key — กรุณาตั้งค่าตัวแปร OPENWEATHER_API_KEY ...` |
| สะกดชื่อเมืองผิด | `❌ ไม่พบเมือง "Bangkokk" ...` |
| `--days` เกิน 5 | แจ้งว่าต้องอยู่ระหว่าง 1 ถึง 5 |

## โครงสร้างโปรเจกต์

```text
.
├── weather_cli/
│   ├── cli.py         # สร้าง parser, คำสั่ง help และเรียกคำสั่งย่อย
│   ├── api.py         # เรียก OpenWeatherMap API + จัดการ error
│   ├── summary.py     # ฟังก์ชันช่วยที่ใช้ร่วมกัน (ภาษาคน, หน่วย, วันที่ไทย)
│   ├── table.py       # วาดตารางที่จัดคอลัมน์ภาษาไทยได้ตรง
│   └── commands/      # หนึ่งไฟล์ต่อหนึ่งคำสั่ง = หนึ่ง branch
│       ├── __init__.py    # รายชื่อคำสั่ง (COMMANDS)
│       ├── list_cmd.py    # weather list
│       ├── now.py         # weather now      (คนที่ 1)
│       └── forecast.py    # weather forecast (คนที่ 2)
├── tests/             # unit tests (ไม่ต้องใช้อินเทอร์เน็ตหรือ API key)
├── Dockerfile
├── compose.yml
├── pyproject.toml     # ทำให้ติดตั้งแล้วมีคำสั่ง `weather`
├── requirements.txt   # dependencies ตอนรัน
├── requirements-dev.txt
├── .env.example       # ตัวอย่างการตั้งค่า API key
├── AUTHORS
└── LICENSE
```

## การทดสอบ

```bash
pip install -r requirements-dev.txt
pytest
```

tests ใช้ข้อมูลจำลองแทนการเรียก API จริง จึงรันได้โดยไม่ต้องมี API key

## การทำงานร่วมกันด้วย Git (GitHub flow)

- `main` — โค้ดที่เสถียร พร้อมใช้งานเสมอ
- `list` — ฟีเจอร์ subcommand `list`
- `now` — ฟีเจอร์ของคนที่ 1
- `forecast` — ฟีเจอร์ของคนที่ 2
- `docker` — Dockerfile และ compose.yml
- `docs` — README.md และ AUTHORS

ขั้นตอน: แตก branch จาก `main` → commit งานของตัวเอง → push → เปิด Pull Request → ให้เพื่อนรีวิว → merge เข้า `main`

## ผู้จัดทำ

ดูรายชื่อและหน้าที่ของสมาชิกได้ที่ไฟล์ [AUTHORS](AUTHORS)

ข้อมูลสภาพอากาศจาก [OpenWeatherMap](https://openweathermap.org/) · สัญญาอนุญาต [MIT](LICENSE)
