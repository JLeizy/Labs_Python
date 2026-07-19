import os
import shutil

os.makedirs("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1", exist_ok=True)
file_1 = open("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1\\t1.txt", "w", encoding="UTF-8")
file_1.write("Иванов Иван Иванович, 1965 года рождения, место жительства г. Саратов\n")
file_1.close()

file_2 = open("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\t2.txt", "w", encoding="UTF-8")
file_2.write("Петров Сергей Федорович, 1966 года рождения, место жительства г.Энгельс\n")
file_2.close()

file_1 = open("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1\\t1.txt", "r", encoding="UTF-8")
cont_1 = file_1.read()
file_1.close()

file_2 = open("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\t2.txt", "r", encoding="UTF-8")
cont_2 = file_2.read()
file_2.close()

os.makedirs("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2", exist_ok=True)

file_3 = open("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2\\t3.txt", "w", encoding="UTF-8")
file_3.write(cont_1)
file_3.write(cont_2)
file_3.close()

print("Информация о файлах после создания:")
file_1_stat = os.stat("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1\\t1.txt")
print("Файл: C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1\\t1.txt")
print("Размер:", file_1_stat.st_size, "байт")

file_2_stat = os.stat("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\t2.txt")
print("Файл: C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\t2.txt")
print("Размер:", file_2_stat.st_size, "байт")


file_3_stat = os.stat("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2\\t3.txt")
print("Файл: C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2\\t3.txt")
print("Размер:", file_3_stat.st_size, "байт")

shutil.move("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\t2.txt", "C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2\\t2.txt")
print("Файл t2.txt перенесён в K2.")

shutil.copy2("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1\\t1.txt", "C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2\\t1.txt")
print("Файл t1.txt скопирован в K2.")

all_path = "C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\ALL"
if os.path.exists(all_path):
    shutil.rmtree(all_path)
os.rename("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K2", "C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\ALL")
print("Папка K2 переименована в ALL.")

shutil.rmtree("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\K1")
print("Папка K1 удалена.")

print("Информация о файлах в папке ALL:")
for file_name in os.listdir("C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\ALL"):
    file_path = "C:\\Лабы Инстр ПО\\Лаб №10\\Lab10_zadanie3\\ALL\\" + file_name
    if os.path.isfile(file_path):
        stat = os.stat(file_path)
        print("Файл:", file_name)
        print("Полный путь:", file_path)
        print("Размер:", stat.st_size, "байт")
