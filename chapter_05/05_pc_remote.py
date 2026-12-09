# 05_pc_remote.py — [확장] PC의 파이썬에서 Pico에게 명령 보내기
# ※ 이 파일은 Pico가 아니라 PC에서 실행합니다!
#    Thonny 오른쪽 아래 인터프리터를 "Local Python 3"로 바꾼 뒤 F5
# ※ Pico에서는 04_web_remote.py가 실행 중이어야 합니다. (Thonny 창을 하나 더 열거나 main.py로 저장)
import urllib.request

PICO = "http://192.168.0.99"        # 내 Pico 주소로!

def send(command):
    url = PICO + command
    try:
        urllib.request.urlopen(url, timeout=3).read()
        print("보냄:", url)
    except Exception:
        print("실패: 주소와 Wi-Fi를 확인하세요 →", url)

menu = {"1": "/red/on", "2": "/red/off",
        "3": "/door/open", "4": "/door/close"}

while True:
    key = input("1:빨강 켜기  2:빨강 끄기  3:문 열기  4:문 닫기  q:끝 > ")
    if key == "q":
        break
    if key in menu:
        send(menu[key])
    else:
        print("1~4 또는 q를 입력하세요")
