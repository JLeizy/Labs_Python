class time:
    day = None
    month = None
    year = None

    def __init__ (self, day, month, year):
        self.day = day
        self.month= month
        self.year = year

    def show(self):
        print("День:", self.day, "Месяц:", self.month, "Год:", self.year, "\n")

    def __del__(self):
        print("Объект удален")

    def next_year(self):
         self.year += 1
    
    def before_data(self):
        self.day -= 2
        while self.day <= 0:
            self.month -= 1
            if self.month == 0:
                self.month = 12
                self.year -= 1

data_const = time(12, 9, 2025)
print(data_const.show())

c = int(input("Введите день:"))
m = int(input("Введите месяц:"))
y = int(input("Введите год:"))

data = time(c, m ,y)
print(data.show())

data.next_year()
data.before_data()
print(data.show())

del data