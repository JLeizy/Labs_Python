class auto:
    size_of_bak = None
    rashod_topliva = None
    sred_speed = None
    
    def __init__(self, size_of_bak, rashod_topliva, sred_speed):
        self.size_of_bak = size_of_bak
        self.rashod_topliva = rashod_topliva
        self.sred_speed = sred_speed

    @property
    def size_of_bak(self):
        return self.__size_of_bak
    
    @size_of_bak.setter
    def size_of_bak(self, value):
        if value <= 0:
            return f"Емкость бака должна быть положительной"
        else:
            self.__size_of_bak = value

    @property
    def rashod_topliva(self):
        return self.__rashod_topliva
    
    @rashod_topliva.setter
    def rashod_topliva(self, value):
        if value <= 0:
            return f"Расход топлива должен быть положительной"
        else:
            self.__rashod_topliva = value
    
    @property
    def sred_speed(self):
        return self.__sred_speed
    
    @sred_speed.setter
    def sred_speed(self, value):
        if value <= 0:
            return f"Средняя скорость должна быть положительной"
        else:
            self.__sred_speed = value

    def __str__(self):
        return f"Автомобиль, емкость бака: {self.size_of_bak}, расход топлива: {self.rashod_topliva}, средняя скорость: {self.sred_speed}" 
    
    def rastoyanie(self):
        if self.__rashod_topliva == 0:
            return f'Неприемлимое значение'
        else:
            return (self.__size_of_bak / self.__rashod_topliva) * 100
        
class truck(auto):
    massa = None
    def __init__(self, size_of_bak, rashod_topliva, sred_speed, massa):
        super().__init__(size_of_bak, rashod_topliva, sred_speed)
        self.__massa = massa

    @property
    def massa(self):
        return self.__massa

    @massa.setter
    def massa(self, value):
        if value <= 0:
            return f"Некорректность"
        else:
            self.__massa = value

    def sootnoshenie_gr(self):
        if self._auto__rashod_topliva == 0:
            return f"Некорректность"
        else:
            fuel_250 = (250 / 100) * self._auto__rashod_topliva  
        return self.__massa_gr / fuel_250
    
class bus(auto):
    def __init__(self, size_of_bak, rashod_topliva, sred_speed, count_pass):
        super().__init__(size_of_bak, rashod_topliva, sred_speed)
        self.__count_pass = count_pass
        
    @property
    def count_pass(self):
        return self.__count_pass
    
    @ count_pass.setter
    def count_pass(self, value):
        if value <= 0:
            return f"Некоррекктность"
        else:
            self.count_pass = value
        
    def sootnoshenie_pass(self):
        fuel_250 = (250 / 100) * self.rashod_topliva
        return self.count_pass / fuel_250

t = truck(80, 25, 70, 5000)
print(t)
print("Расстояние до пустого бака:", t.rastoyanie())
print("Соотношение груза к топливу на 250 км:", t.sootnoshenie_gr())

b = bus(120, 30, 60, 40)
print(b)
print("Расстояние до пустого бака:", b.rastoyanie())
print("Соотношение пассажиров к топливу на 250 км:", b.sootnoshenie_pass())