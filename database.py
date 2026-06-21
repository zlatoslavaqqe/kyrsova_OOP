import sqlite3


class Database:
    def __init__(self):
        self.connection = sqlite3.connect("ects.db")
        self.create_table()
        self.insert_test_data()

    def create_table(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ectsstudents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                course TEXT,
                speciality_number TEXT,
                speciality_name TEXT,
                surname TEXT,
                name TEXT,
                national_scale TEXT,
                quantity INTEGER,
                ects_scale TEXT
            )
        """)

        self.connection.commit()

    def insert_test_data(self):
        cursor = self.connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM ectsstudents")
        count = cursor.fetchone()[0]

        if count == 0:
            cursor.executemany("""
                INSERT INTO ectsstudents
                (course, speciality_number, speciality_name, surname, name,
                 national_scale, quantity, ects_scale)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, [
                ("4", "122", "Комп'ютерні науки", "Іваненко", "Петро", "Відмінно", 95, "A"),
                ("4", "122", "Комп'ютерні науки", "Петренко", "Олена", "Добре", 82, "B"),
                ("4", "122", "Комп'ютерні науки", "Мельник", "Анна", "Задовільно", 74, "C")
            ])

            self.connection.commit()

    def get_students(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT 
                course,
                speciality_number,
                speciality_name,
                surname,
                name,
                national_scale,
                quantity,
                ects_scale
            FROM ectsstudents
        """)

        students = cursor.fetchall()
        return students

    def close(self):
        self.connection.close()