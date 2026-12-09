# 03_web_servo.py — 실습3 웹으로 서보모터(문) 각도 제어
# 예) http://192.168.0.50/servo/90  →  서보 90도
from machine import Pin, PWM
import myweb

servo = PWM(Pin(18))
servo.freq(50)

def set_angle(angle):
    pulse = 500 + angle * 2000 / 180
    servo.duty_u16(int(pulse * 65535 / 20000))

def page(angle):
    html = """<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { font-family: sans-serif; text-align: center; }
a { display: inline-block; width: 28%; padding: 18px 0; margin: 6px;
    border-radius: 12px; background: #2f6fb0; color: white;
    text-decoration: none; font-size: 20px; }
</style></head><body>
<h1>서보 리모컨</h1>
<h2>지금 각도: """ + str(angle) + """도</h2>
<a href="/servo/0">0도</a>
<a href="/servo/45">45도</a>
<a href="/servo/90">90도</a>
<a href="/servo/135">135도</a>
<a href="/servo/180">180도</a>
</body></html>"""
    return html

angle = 0
set_angle(angle)
myweb.connect()
server = myweb.start_server()

while True:
    client, who = server.accept()
    path = myweb.get_path(client)
    print("명령:", path)

    if path.startswith("/servo/"):
        angle = int(path[7:])            # "/servo/90" → 90
        set_angle(angle)

    myweb.send_page(client, page(angle))
