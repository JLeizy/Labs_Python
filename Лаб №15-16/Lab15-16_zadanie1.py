import requests

url = "https://catfact.ninja/fact"

response = requests.get(url)

data = response.json()

print("Статус-код:", response.status_code)
print("Content-Length:", response.headers.get("Content-Length"))
print("Факт:", data["fact"])