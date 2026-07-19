class shop:
    price = None
    count = None

    def __init__(self, price, count):
        self.price = price
        self.count = count    

    def show(self):
        print("Цена:", self.price, ' ', "Количество", self.count, '\n')
    
    def total_price(self):
        return self.price * self.count
    
price = float(input("Введите цену товара:"))
count = int(input("Введите количество товара:"))

praise_market = shop(price, count)
praise_market.show()
print("Общая стоимость товара", praise_market.total_price())