from urllib.parse import urljoin

def make_absolute_urls(base_url, links):
    result = []

    for link in links:
        full_url = urljoin(base_url, link)
        result.append(full_url)

    return result

base_url = "https://example.com/docs/"

links = [
    "/images/logo.png",
    "/css/style.css",
    "/js/script.js"
]

absolute_urls = make_absolute_urls(base_url, links)

print("Абсолютные ссылки:")
for url in absolute_urls:
    print(url)