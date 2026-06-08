import socket

HOST = '127.0.0.1'
PORT = 65432

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server is listening...")
conn, addr = server.accept()
print(f"Client connected: {addr}")

while True:
    message = conn.recv(1024).decode()
    if not message or message.lower() == 'bye':
        print("Client disconnected.")
        break
    print(f"Client: {message}")
    reply = input("You (server): ")
    conn.sendall(reply.encode())

conn.close()