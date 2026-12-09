# 04_web_remote.py — 실습4 스마트폰 웹 리모컨 (LED + 자동문)
# 스마트폰과 Pico가 같은 Wi-Fi에 연결되어 있어야 합니다.
from machine import Pin, PWM
import myweb

red = Pin(13, Pin.OUT)
green = Pin(15, Pin.OUT)
servo = PWM(Pin(18))
servo.freq(50)

def set_angle(angle):
    pulse = 500 + angle * 2000 / 180
    servo.duty_u16(int(pulse * 65535 / 20000))

def on_off(value):
    if value == 1:
        return "켜짐"
    return "꺼짐"

def page():
    if door_open:
        door = "열림"
    else:
        door = "닫힘"
    html = """<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { font-family: sans-serif; text-align: center; background: #f1f4f7; }
.box { background: white; border-radius: 16px; padding: 12px; margin: 12px; }
a { display: inline-block; width: 40%; padding: 16px 0; margin: 5px;
    border-radius: 12px; color: white; text-decoration: none; font-size: 19px; }
</style></head><body>
<h1>우리 집 리모컨</h1>
<div class="box"><h2>빨강 LED: """ + on_off(red.value()) + """</h2>
<a href="/red/on" style="background:#e5484d">켜기</a>
<a href="/red/off" style="background:#888">끄기</a></div>
<div class="box"><h2>초록 LED: """ + on_off(green.value()) + """</h2>
<a href="/green/on" style="background:#30a46c">켜기</a>
<a href="/green/off" style="background:#888">끄기</a></div>
<div class="box"><h2>현관문: """ + door + """</h2>
<a href="/door/open" style="background:#f08c2e">열기</a>
<a href="/door/close" style="background:#2f6fb0">닫기</a></div>
</body></html>"""
    return html

door_open = False
set_angle(0)
myweb.connect()
server = myweb.start_server()

while True:
    client, who = server.accept()
    path = myweb.get_path(client)
    print("명령:", path)

    if path == "/red/on":
        red.value(1)
    elif path == "/red/off":
        red.value(0)
    elif path == "/green/on":
        green.value(1)
    elif path == "/green/off":
        green.value(0)
    elif path == "/door/open":
        set_angle(90)
        door_open = True
    elif path == "/door/close":
        set_angle(0)
        door_open = False

    myweb.send_page(client, page())
