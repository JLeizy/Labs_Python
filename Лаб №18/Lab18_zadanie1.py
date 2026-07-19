import sqlite3

conn = sqlite3.connect("personnel.db")
cursor = conn.cursor()
cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT,
    location TEXT,
    head_name TEXT NOT NULL,
    created_date TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    position TEXT NOT NULL,
    hire_date TEXT NOT NULL,
    salary REAL NOT NULL,
    department_id INTEGER NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments(id) ON DELETE CASCADE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS hr_documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doc_type TEXT NOT NULL,
    doc_date TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'active',
    employee_id INTEGER NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE
)
""")

conn.commit()

cursor.execute("INSERT INTO departments (name, phone, location, head_name, created_date) VALUES (?, ?, ?, ?, ?)",
               ("Отдел кадров", "111", "Корпус 1", "Иванов", "2020-01-01"))
cursor.execute("INSERT INTO departments (name, phone, location, head_name, created_date) VALUES (?, ?, ?, ?, ?)",
               ("Бухгалтерия", "222", "Корпус 2", "Петрова", "2020-02-01"))
conn.commit()

cursor.execute("INSERT INTO employees (first_name, last_name, position, hire_date, salary, department_id) VALUES (?, ?, ?, ?, ?, ?)",
               ("Сергей", "Кузнецов", "Инспектор", "2020-03-01", 45000, 1))
cursor.execute("INSERT INTO employees (first_name, last_name, position, hire_date, salary, department_id) VALUES (?, ?, ?, ?, ?, ?)",
               ("Елена", "Смирнова", "Бухгалтер", "2020-04-15", 50000, 2))
conn.commit()

cursor.execute("INSERT INTO hr_documents (doc_type, doc_date, description, employee_id) VALUES (?, ?, ?, ?)",
               ("Приказ о приёме", "2020-03-01", "Принят на должность инспектора", 1))
cursor.execute("INSERT INTO hr_documents (doc_type, doc_date, description, employee_id) VALUES (?, ?, ?, ?)",
               ("Заявление на отпуск", "2021-07-01", "Отпуск", 1))
conn.commit()

cursor.execute("SELECT * FROM departments")
print("Departments:", cursor.fetchall())

cursor.execute("SELECT * FROM employees")
print("Employees:", cursor.fetchall())

cursor.execute("SELECT * FROM hr_documents")
print("Documents:", cursor.fetchall())

cursor.execute("UPDATE employees SET salary = ? WHERE id = ?", (47000, 1))
conn.commit()
cursor.execute("SELECT * FROM employees WHERE id = 1")
print("Updated employee:", cursor.fetchone())

cursor.execute("DELETE FROM hr_documents WHERE id = ?", (2,))
conn.commit()
cursor.execute("SELECT * FROM hr_documents")
print("Documents after delete:", cursor.fetchall())

conn.close()