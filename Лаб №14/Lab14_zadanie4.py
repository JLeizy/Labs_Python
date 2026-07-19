from urllib.parse import urlencode, parse_qs, quote, quote_plus

data = {
    "name": "Иван Петров",
    "city": "Санкт-Петербург",
    "age": 25
}

query_string = urlencode(data)
print("Закодированная строка:")
print(query_string)

decoded_data = parse_qs(query_string)
print("\nДекодирование обратно в словарь:")
print(decoded_data)

print("\nРазница между quote и quote_plus:")
text = "Иван Петров"
print("quote:", quote(text))
print("quote_plus:", quote_plus(text))

print("\nКириллица:")
data2 = {
    "name": "Иван",
    "city": "Москва"
}
query_string2 = urlencode(data2)
print(query_string2)
print(parse_qs(query_string2))