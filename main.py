import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from database import Database
from document_generator import DocumentGenerator


class ECTSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ECTS Document Generator")
        self.root.geometry("1000x500")

        self.students = []
        self.template_path = ""
        self.output_folder = "generated_docs"

        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)

        self.create_interface()

    def create_interface(self):
        self.table = ttk.Treeview(
            self.root,
            columns=(
                "course",
                "speciality_number",
                "speciality_name",
                "surname",
                "name",
                "national_scale",
                "quantity",
                "ects_scale"
            ),
            show="headings"
        )

        headings = [
            ("course", "Курс"),
            ("speciality_number", "№ спеціальності"),
            ("speciality_name", "Назва спеціальності"),
            ("surname", "Прізвище"),
            ("name", "Ім’я"),
            ("national_scale", "Нац. шкала"),
            ("quantity", "Бали"),
            ("ects_scale", "ECTS")
        ]

        for column, title in headings:
            self.table.heading(column, text=title)
            self.table.column(column, width=120)

        self.table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Завантажити дані", command=self.load_data).grid(row=0, column=0, padx=10)
        tk.Button(button_frame, text="Вибрати шаблон", command=self.select_template).grid(row=0, column=1, padx=10)
        tk.Button(button_frame, text="Вибрати папку", command=self.select_output_folder).grid(row=0, column=2, padx=10)
        tk.Button(button_frame, text="Згенерувати документи", command=self.generate_documents).grid(row=0, column=3, padx=10)

    def load_data(self):
        try:
            db = Database()
            self.students = db.get_students()
            db.close()

            for row in self.table.get_children():
                self.table.delete(row)

            for student in self.students:
                self.table.insert("", tk.END, values=student)

            messagebox.showinfo("Успіх", "Дані успішно завантажено з бази даних")

        except Exception as error:
            messagebox.showerror("Помилка", f"Не вдалося завантажити дані:\n{error}")

    def select_template(self):
        self.template_path = filedialog.askopenfilename(
            title="Виберіть шаблон Word",
            filetypes=[("Word documents", "*.docx")]
        )

        if self.template_path:
            messagebox.showinfo("Шаблон", "Шаблон документа обрано")

    def select_output_folder(self):
        folder = filedialog.askdirectory(title="Виберіть папку для збереження")

        if folder:
            self.output_folder = folder
            messagebox.showinfo("Папка", "Папку для збереження обрано")

    def generate_documents(self):
        if not self.students:
            messagebox.showwarning("Увага", "Спочатку завантажте дані з бази")
            return

        if not self.template_path:
            messagebox.showwarning("Увага", "Спочатку виберіть шаблон документа")
            return

        try:
            generator = DocumentGenerator(self.template_path, self.output_folder)

            for student in self.students:
                generator.generate_document(student)

            messagebox.showinfo("Успіх", "Документи успішно згенеровано")

        except Exception as error:
            messagebox.showerror("Помилка", f"Не вдалося створити документи:\n{error}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ECTSApp(root)
    root.mainloop()