import requests

api_url = "https://randomfox.ca/floof/"

response = requests.get(api_url)
data = response.json()

image_url = data["image"]

image_response = requests.get(image_url)

with open("random_fox.jpg", "wb") as file:
    file.write(image_response.content)

print("Файл random_fox.jpg сохранён")