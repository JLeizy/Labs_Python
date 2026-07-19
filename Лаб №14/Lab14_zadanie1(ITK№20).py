import urllib.parse, requests

site = "https://ubuntu.com/"
url1 = "https://ubuntu.com/desktop"
url2 = "https://ubuntu.com/download/desktop"
print("Страница 1:", url1)
print("Страница 2:", url2)

parsed1 = urllib.parse.urlparse(url1)
parsed2 = urllib.parse.urlparse(url2)

print("URL1:")
print("scheme", parsed1.scheme)
print("netloc", parsed1.netloc)
print("path", parsed1.path)
print("params", parsed1.params)
print("query", parsed1.query)
print("fragment", parsed1.fragment)

print("URL2:")
print("scheme", parsed2.scheme)
print("netloc", parsed2.netloc)
print("path", parsed2.path)
print("params", parsed2.params)
print("query", parsed2.query)
print("fragment", parsed2.fragment)

new_parts = (parsed1.scheme, parsed1.netloc, parsed2.path, '', '', '')
new_url = urllib.parse.urlunparse(new_parts)

print("Собраннный url", new_url)
info_url = "https://ubuntu.com/about"
output_file = "ubuntu_about.html"
print("Загружаю страницу:", info_url)
response = requests.get(info_url)
with open(output_file, "w", encoding="utf-8") as f:
    f.write(response.text)
print("Страница сохранена в файл:", output_file)
