import socket
from urllib.parse import urlparse

url = input("Введите URL: ")

parsed_url = urlparse(url)

host = parsed_url.netloc
path = parsed_url.path

if path == "":
    path = "/"

if parsed_url.query != "":
    path = path + "?" + parsed_url.query

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, 80))

request = f"GET {path} HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\n\r\n"
client.sendall(request.encode("utf-8"))

response = b""

while True:
    data = client.recv(4096)
    if not data:
        break
    response += data

client.close()

response_text = response.decode("utf-8", errors="replace")

parts = response_text.split("\r\n\r\n", 1)

headers = parts[0]
body = ""

if len(parts) > 1:
    body = parts[1]

print("ЗАГОЛОВКИ:")
print(headers)

print("ТЕЛО:")
print(body)