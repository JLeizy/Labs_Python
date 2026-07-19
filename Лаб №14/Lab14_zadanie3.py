from urllib.parse import urlunparse, urlparse

scheme = "https"
netloc = "api.github.com"
path = "users/octocat/repos"
params = ""
query = "per_page=10&page=1"
fragment = "top"

url = urlunparse((scheme, netloc, path, params, query, fragment))

print("Итоговый URL:")
print(url)

parsed = urlparse(url)

print("\nРазбор URL обратно:")
print("scheme:", parsed.scheme)
print("netloc:", parsed.netloc)
print("path:", parsed.path)
print("params:", parsed.params)
print("query:", parsed.query)
print("fragment:", parsed.fragment)

print("\nПроверка совпадения:")
print(parsed.scheme == scheme)
print(parsed.netloc == netloc)
print(parsed.path == path)
print(parsed.params == params)
print(parsed.query == query)
print(parsed.fragment == fragment)

print("\nПример вики-страницы:")
title = "Python_Language"
wiki_url = "https://" + "wiki.org" + "/" + "wiki" + "/" + title
print(wiki_url)