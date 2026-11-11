import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Terhubung ke server!")

while True:
    pesan = input("Ketik pesan (ketik 'keluar' untuk berhenti): ")

    if pesan.lower() == "keluar":
        break

    client.sendall(pesan.encode("utf-8"))

    balasan = client.recv(1024).decode("utf-8")
    print("Balasan server:", balasan)

client.close()