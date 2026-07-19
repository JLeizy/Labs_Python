from urllib.parse import urlparse

def parse_url(url):
    result = urlparse(url)
    return {
        "scheme": result.scheme,
        "netloc": result.netloc,
        "path": result.path,
        "params": result.params,
        "query": result.query,
        "fragment": result.fragment
    }

url = "ftp://ftp.example.com/pub/file.txt"

data = parse_url(url)

print("Разбор URL:")
for key in data:
    print(key + ":", data[key])