# myweb.py — 5차시부터 계속 쓰는 '내가 만든 모듈'
# ※ config.py와 함께 Thonny에서 "Raspberry Pi Pico"(보드 내부)에 저장하세요.
import network
import socket
import time
from machine import Pin
import config


def connect():
    """Wi-Fi에 연결하고 IP 주소를 돌려준다 (1차시 코드와 같음)"""
    led = Pin("LED", Pin.OUT)
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("Wi-Fi 연결 중:", config.SSID)
        wlan.connect(config.SSID, config.PASSWORD)
        for i in range(20):
            if wlan.isconnected():
                break
            led.toggle()
            time.sleep(0.5)
    if wlan.isconnected():
        led.on()
        ip = wlan.ifconfig()[0]
        print("연결 성공! 브라우저 주소창에 입력: http://" + ip)
        return ip
    led.off()
    print("연결 실패, 상태 코드:", wlan.status())
    return None


def start_server():
    """80번 문(포트)을 열고 손님(브라우저)을 기다릴 준비"""
    addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
    server = socket.socket()
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(addr)
    server.listen(1)
    return server


def get_path(client):
    """요청 첫 줄 'GET /red/on HTTP/1.1' 에서 '/red/on'만 꺼낸다"""
    try:
        request = client.recv(1024).decode()
        return request.split(" ")[1]
    except Exception:
        return "/"


def send_page(client, html):
    """웹페이지(HTML)를 보내고 연결을 닫는다"""
    client.send("HTTP/1.0 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n")
    client.send(html)
    client.close()
