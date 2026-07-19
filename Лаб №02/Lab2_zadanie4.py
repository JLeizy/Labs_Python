price = float(input("Введите сумму покупки"))

if price > 1000:
    price = price * 0.95
    print("Сумма покупки = ", price, " скидка 5%")
elif  price <= 1000 and price > 500:
    price = price * 0.97
    print("Сумма покупки = ", price, " скидка 3%")
else:
    price = price
    print(price)
