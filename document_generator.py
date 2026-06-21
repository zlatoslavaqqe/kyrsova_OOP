import os
from docx import Document


class DocumentGenerator:
    def __init__(self, template_path, output_folder):
        self.template_path = template_path
        self.output_folder = output_folder

    def generate_document(self, student):
        document = Document(self.template_path)

        replacements = {
            "{{course}}": str(student[0]),
            "{{speciality_number}}": str(student[1]),
            "{{speciality_name}}": str(student[2]),
            "{{surname}}": str(student[3]),
            "{{name}}": str(student[4]),
            "{{national_scale}}": str(student[5]),
            "{{quantity}}": str(student[6]),
            "{{ects_scale}}": str(student[7])
        }

        for paragraph in document.paragraphs:
            for key, value in replacements.items():
                paragraph.text = paragraph.text.replace(key, value)

        file_name = f"{student[3]}_{student[4]}.docx"
        output_path = os.path.join(self.output_folder, file_name)

        document.save(output_path)
        return output_path