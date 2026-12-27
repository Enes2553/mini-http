import socket
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8080

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"Dinleniyor {HOST}:{PORT}...")

while True:
    conn, addr = server_socket.accept()

    istek = conn.recv(4096)
    print(istek)

    if not istek:
        conn.close()
        continue

    ilk_satir = istek.splitlines()[0].decode("utf-8")
    parcalar = ilk_satir.split(" ")
    yol = parcalar[1] if len(parcalar) >= 2 else "/"

    if yol == "/":
        durum = "200 OK"
        icerik_turu = "text/html; charset=utf-8"
        govde = Path("public/index.html").read_text(encoding="utf-8")
    elif yol == "/hakkimda":
        durum = "200 OK"
        icerik_turu = "text/plain; charset=utf-8"
        govde = "Enes'in mini HTTP sunucusu"
    else:
        durum = "404 Not Found"
        icerik_turu = "text/plain; charset=utf-8"
        govde = "Sayfa bulunamadi"

    govde_bayt = govde.encode("utf-8")
    cevap = (
        f"HTTP/1.1 {durum}\r\n"
        f"Content-Type: {icerik_turu}\r\n"
        f"Content-Length: {len(govde_bayt)}\r\n"
        f"Connection: close\r\n"
        "\r\n"
    ).encode("utf-8") + govde_bayt

    conn.sendall(cevap)
    conn.close()
