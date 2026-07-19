import urllib.request
from bs4 import BeautifulSoup

url = "https://example.com"

response = urllib.request.urlopen(url)
html = response.read().decode("utf-8")

soup = BeautifulSoup(html, "html.parser")
link = soup.find("a")

print(link["href"])