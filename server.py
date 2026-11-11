import socket

HOST = "127.0.0.1"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server menunggu koneksi...")
print("Program Echo Server menggunakan TCP")

conn, addr = server.accept()
print("Client terhubung:", addr)

while True:
    data = conn.recv(1024)

    if not data:
        break

    pesan = data.decode("utf-8")
    print("Pesan dari client:", pesan)

    conn.sendall(data)

conn.close()
server.close()