import requests

url = "https://jsonplaceholder.typicode.com/todos"

response = requests.get(url)
todos = response.json()

for todo in todos:
    if todo["completed"] == True:
        print(todo["title"])