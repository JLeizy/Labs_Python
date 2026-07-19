import urllib.request

url = "https://ubuntu.com/"

response = urllib.request.urlopen(url)

data = response.read()
text = data.decode("utf-8")

real_url = response.geturl()
headers = response.info()
status_code = response.getcode()

print("URL:", real_url)
print("Код ответа:", status_code)
print("Заголовки:")
print(headers)

file1 = open("ubuntu_page.html", "w", encoding="utf-8")
file1.write(text)
file1.close()

file2 = open("ubuntu_headers.txt", "w", encoding="utf-8")
file2.write(str(headers))
file2.close()

file3 = open("report.txt", "w", encoding="utf-8")
file3.write("Лабораторная работа №22\n")
file3.write("Сайт: " + real_url + "\n")
file3.write("Код ответа: " + str(status_code) + "\n")
file3.write("Минимальный файловый интерфейс:\n")
file3.write("read -> " + str(hasattr(response, "read")) + "\n")
file3.write("readline -> " + str(hasattr(response, "readline")) + "\n")
file3.close()

response.close()