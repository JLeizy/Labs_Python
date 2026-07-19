from urllib.parse import urlparse, parse_qs, parse_qsl

url = "http://example.com/?empty="

parsed_url = urlparse(url)

query_string = parsed_url.query

params_dict = parse_qs(query_string, keep_blank_values=True)
params_list = parse_qsl(query_string, keep_blank_values=True)

print("URL:", url)
print("Параметры как словарь:")
print(params_dict)

print("Параметры как список кортежей:")
print(params_list)