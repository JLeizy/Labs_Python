from collections import namedtuple

Student = namedtuple('Student', ['name', 'age', 'mark', 'city'])

students = (
    Student('Гриша', 20, 8, 'Минск'),
    Student('Полина', 19, 9, 'Минск'),
    Student('Михаил', 18, 6, 'Минск'),
    Student('Кирилл', 19, 4, 'Минск'),
    Student('Алена', 21, 10, 'Минск'),
    Student('Дмитрий', 22, 5, 'Минск'),
    Student('Лера', 18, 8, 'Минск')
)

score = 0
for student in students:
    score += student.mark

sred = score / len(students)

name_student = []
for student in students:
    if student.mark >= sred:
        name_student.append(student.name)

name_student = ', '.join(name_student)
print("Ученики:", name_student , "в этом семестре хорошо учаться!")
print("Средняя оценка:",sred)
