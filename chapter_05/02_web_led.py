# 02_web_led.py — 실습2 웹으로 LED 켜고 끄기
# 주소 뒤의 '경로'로 명령을 구분합니다.  예) http://192.168.0.50/red/on
from machine import Pin
import myweb

red = Pin(13, Pin.OUT)
green = Pin(15, Pin.OUT)

def page():
    html = """<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body { font-family: sans-serif; text-align: center; }
a { display: inline-block; width: 40%; padding: 18px 0; margin: 6px;
    border-radius: 12px; color: white; text-decoration: none; font-size: 20px; }
</style></head><body>
<h1>LED 리모컨</h1>
<a href="/red/on" style="background:#e5484d">빨강 켜기</a>
<a href="/red/off" style="background:#888">빨강 끄기</a>
<a href="/green/on" style="background:#30a46c">초록 켜기</a>
<a href="/green/off" style="background:#888">초록 끄기</a>
</body></html>"""
    return html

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

    myweb.send_page(client, page())
