import requests
from requests.adapters import HTTPAdapter
import time

url = "https://ubuntu.com/"

s = requests.Session()
s.mount("https://", HTTPAdapter(pool_connections=10, pool_maxsize=10))

t1 = []
start = time.time()
for i in range(10):
    r = s.get(url)
    t1.append(r.elapsed.total_seconds())
end = time.time()

print("10 соединений")
print("Статус:", r.status_code)
print("Общее время:", round(end - start, 4), "сек")
print("Среднее время:", round(sum(t1) / len(t1), 4), "сек")

time10_total = round(end - start, 4)
time10_avg = round(sum(t1) / len(t1), 4)
status10 = r.status_code

s = requests.Session()
s.mount("https://", HTTPAdapter(pool_connections=100, pool_maxsize=100))

t2 = []
start = time.time()
for i in range(100):
    r = s.get(url)
    t2.append(r.elapsed.total_seconds())
end = time.time()

print()
print("100 соединений")
print("Статус:", r.status_code)
print("Общее время:", round(end - start, 4), "сек")
print("Среднее время:", round(sum(t2) / len(t2), 4), "сек")

time100_total = round(end - start, 4)
time100_avg = round(sum(t2) / len(t2), 4)
status100 = r.status_code

file = open("results.txt", "w", encoding="utf-8")
file.write("Сайт: " + url + "\n\n")
file.write("10 соединений\n")
file.write("Статус: " + str(status10) + "\n")
file.write("Общее время: " + str(time10_total) + " сек\n")
file.write("Среднее время: " + str(time10_avg) + " сек\n\n")
file.write("100 соединений\n")
file.write("Статус: " + str(status100) + "\n")
file.write("Общее время: " + str(time100_total) + " сек\n")
file.write("Среднее время: " + str(time100_avg) + " сек\n")
file.close()

print()
print("Результаты сохранены в файл results.txt")