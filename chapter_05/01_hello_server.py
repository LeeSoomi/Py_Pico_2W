# 01_hello_server.py — 실습1 나의 첫 웹서버
# 준비: config.py와 myweb.py를 Pico에 먼저 저장하세요.
import socket
import myweb

HEADER = "HTTP/1.0 200 OK\r\n"
HEADER = HEADER + "Content-Type: text/html; charset=utf-8\r\n\r\n"

ip = myweb.connect()                    # 1) Wi-Fi 연결

addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()                # 2) 서버 만들기
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(addr)                       #    80번 문 열기
server.listen(1)
print("손님(브라우저)을 기다리는 중...")

count = 0
while True:
    client, who = server.accept()       # 3) 손님 기다리기
    request = client.recv(1024).decode()
    print("요청:", request.split("\r\n")[0])
    count = count + 1

    html = "<h1>Hello! Pico 2W 웹서버</h1>"
    html = html + "<p>방문 횟수: " + str(count) + "</p>"

    client.send(HEADER)                 # 4) 응답 보내기
    client.send(html)
    client.close()
