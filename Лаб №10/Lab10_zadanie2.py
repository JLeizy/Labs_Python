# Вначале создам просто файл и помещу в него строки на случай если файла не будет
# В противном случае задание будет выполнено некорректно

file = open("file_str.txt", "w", encoding = 'UTF-8')
print("Введите произвольный текст в файл. Для выхода нажмите Enter")

while True:
    line = input("-> ")
    if line == "":
        break
    file.write(line + '\n')

file.close()

file = open("file_str.txt", "r", encoding = 'UTF-8')
max_length = 0
max_str = ""

for line in file:
    clear_str = line.rstrip('\n')
    length = len(clear_str)
    if length > max_length:
        max_length = length
        max_str = clear_str

file.close()
print("Самая длинная строка:", max_str, "\n", "Её длина:", max_length, sep = "")