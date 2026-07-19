my_tuple = (5,5,3,1,9)
my_tuple2 = (5,5,2.1,'1',9)

num = True
for i in my_tuple:
    if type(i) != int:
        num = False
        break

if num == True:
    new_tuple = tuple(sorted(my_tuple))
else:
    new_tuple = my_tuple

print ("Первый кортеж:", new_tuple)

num = True
for i in my_tuple2:
    if type(i) != int:
        num = False
        break

if num == True:
    new_tuple2 = tuple(sorted(my_tuple2))
else:
    new_tuple2 = my_tuple2

print("Второй кортеж:",new_tuple2)