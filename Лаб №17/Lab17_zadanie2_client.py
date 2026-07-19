import socket
import threading
import sys

host = "localhost"
port = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

username = input("Введите имя: ")
client.sendall(username.encode("utf-8"))

def receive_messages():
    while True:
        data = client.recv(1024)
        if not data:
            break
        print(data.decode("utf-8"), end="")

def send_messages():
    while True:
        message = sys.stdin.readline().strip()
        if message == "/exit":
            client.shutdown(socket.SHUT_WR)
            break
        client.sendall(message.encode("utf-8"))

thread1 = threading.Thread(target=receive_messages)
thread2 = threading.Thread(target=send_messages)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

client.close()