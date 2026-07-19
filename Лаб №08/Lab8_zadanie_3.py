def sum_cifr_of_natural_num(n):
    sum = 0
    while(n > 0):
        sum = sum + (n % 10)
        n = n//10
    return sum

num_1 = int(input("Введите 1-ое натуральное число"))
num_2 = int(input("Введите 2-ое натуральное число"))

sum_1 = sum_cifr_of_natural_num(num_1)
sum_2 = sum_cifr_of_natural_num(num_2)

if (sum_1 > sum_2):
    print("Сумма цифр 1-ого числа больше")
elif (sum_2 > sum_1):
    print("Сумма цифр 2-ого числа больше")
else:
    print("Суммы цифр обоих чисел равны")
