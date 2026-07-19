import socket

host = "localhost"
port = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen(1)

print("Сервер запущен и ждет подключение...")

client_socket, client_address = server.accept()
print("Подключился клиент:", client_address)

data = client_socket.recv(1024)
message = data.decode("utf-8")

print("Получено:", message)

client_socket.sendall(data)

client_socket.close()
server.close()