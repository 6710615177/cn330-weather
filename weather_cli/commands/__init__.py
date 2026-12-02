"""คำสั่งย่อยแต่ละตัวอยู่ในไฟล์ของตัวเอง (หนึ่งไฟล์ต่อหนึ่ง branch/สมาชิก)

แต่ละไฟล์ต้องมี:
    NAME            ชื่อคำสั่ง เช่น "now"
    HELP            คำอธิบายสั้น ๆ ที่แสดงใน `weather help`
    add_arguments(parser)
    run(args, make_client) -> int
และถ้ามี DATA_TYPE = (ประเภท, คำอธิบาย, ตัวอย่างคำสั่ง) จะแสดงใน `weather list`

เพิ่มคำสั่งใหม่: สร้างไฟล์ แล้วเพิ่มบรรทัด import และชื่อไฟล์ลงใน COMMANDS ด้านล่าง
"""
from weather_cli.commands import list_cmd
from weather_cli.commands import now
from weather_cli.commands import list_cmd, now, forecast

COMMANDS = [
    list_cmd,
    now,
    forecast,
]
