import socket
import threading

host = "localhost"
port = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()

clients = []
history = []

print("Чат-сервер запущен...")

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            client.sendall((message + "\n").encode("utf-8"))

def handle_client(client_socket):
    username = client_socket.recv(1024).decode("utf-8").strip()

    clients.append(client_socket)

    if history:
        client_socket.sendall("Последние сообщения:\n".encode("utf-8"))
        for msg in history:
            client_socket.sendall((msg + "\n").encode("utf-8"))

    while True:
        data = client_socket.recv(1024)
        if not data:
            break

        text = data.decode("utf-8").strip()
        if text == "":
            continue

        full_message = username + ": " + text
        print(full_message)

        history.append(full_message)
        if len(history) > 10:
            history.pop(0)

        broadcast(full_message, client_socket)

    clients.remove(client_socket)
    client_socket.close()
    print(username, "отключился")

while True:
    client_socket, client_address = server.accept()
    print("Новое подключение:", client_address)

    thread = threading.Thread(target=handle_client, args=(client_socket,))
    thread.start()