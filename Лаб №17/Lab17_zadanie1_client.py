import socket

host = "localhost"
port = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

message = input("Введите сообщение: ")
client.sendall(message.encode("utf-8"))

data = client.recv(1024)
print("Ответ сервера:", data.decode("utf-8"))

client.close()