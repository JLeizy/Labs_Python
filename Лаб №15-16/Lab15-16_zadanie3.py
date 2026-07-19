from bs4 import BeautifulSoup

html = '<p class="info">Текст1</p><p class="info">Текст2</p>'

soup = BeautifulSoup(html, "html.parser")

items = soup.find_all("p", class_="info")

for item in items:
    print(item.text)