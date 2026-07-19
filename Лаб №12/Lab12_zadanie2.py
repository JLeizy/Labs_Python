class Kadrs:
    x1 = 1000
    x2 = 3000
    x3 = 5000

    def __init__(self, fio, ceh, razryad, specialnost, dolzhnost, stag):
        self.fio = fio
        self.ceh = ceh
        self.razryad = razryad
        self.specialnost = specialnost
        self.dolzhnost = dolzhnost
        self.stag = stag

    def doplata(self, vigovor):
        if vigovor:
            return 0
        if self.stag < 5:
            return 0
        elif self.stag < 10:
            return Kadrs.x1
        elif self.stag < 15:
            return Kadrs.x2
        else:
            return Kadrs.x3

    @staticmethod
    def change_stavki(new_x1, new_x2, new_x3):
        Kadrs.x1 = new_x1
        Kadrs.x2 = new_x2
        Kadrs.x3 = new_x3


rabotniki = [
    Kadrs("Иванов И.И.", 1, 3, "токарь", "рабочий", 2),
    Kadrs("Петров П.П.", 1, 4, "токарь", "рабочий", 7),
    Kadrs("Сидоров С.С.", 2, 5, "слесарь", "рабочий", 12),
    Kadrs("Козлов К.К.", 2, 2, "слесарь", "рабочий", 18),
    Kadrs("Михайлов М.М.", 3, 6, "фрезеровщик", "рабочий", 3),
]

vigovor_month = [
    [False] * 5,
    [False, False, True, True, False],
    [True, False, True, False, False],
]

print("Ведомость доплат за 3 месяца:\n")
print("ФИО                 Стаж  Январь  Февраль  Март")
for i, r in enumerate(rabotniki):
    print(f"{r.fio:20} {r.stag:5}   ", end="")
    for mes in range(3):
        dop = r.doplata(vigovor_month[mes][i])
        print(f"{dop:7}", end=" ")
    print()