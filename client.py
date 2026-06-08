import socket

HOST = '127.0.0.1'
PORT = 65432

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print("Connected to server! Type 'bye' to quit.\n")

while True:
    message = input("You (client): ")
    client.sendall(message.encode())
    if message.lower() == 'bye':
        break
    reply = client.recv(1024).decode()
    print(f"Server: {reply}")

client.close()