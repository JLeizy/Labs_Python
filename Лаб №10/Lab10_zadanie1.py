file= open("file.txt", "w", encoding = 'UTF-8')

n = int(input("Введите число n"))

for i in range(1, n+1):
    line = str(1 / i) 
    file.write(line + '\n')

file.close()

file = open("file.txt", "r", encoding='UTF-8')
counter = 1
lines = file.readlines()
for line in lines:
    if counter % 3 == 0:
        number = float(line.strip())
        print("Строка",  counter, " ", number)
    counter += 1

file.close()