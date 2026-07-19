from click import group


class Student:
    first_name = None
    last_name = None
    group = None

    def __init__(self, first_name, last_name, group):
        self.first_name = first_name
        self.last_name = last_name
        self.group = group
    
    def __str__(self):
        return f"Студент: {self.first_name} {self.last_name}, группа {self.group}" 
    
    def __del__(self):
        print("Объект удален")

student = Student("Александр", "Грушев", "П-007")
print(student)
del student