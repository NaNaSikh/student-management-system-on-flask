from datetime import datetime


class Student:
    def __init__(self,  first_name, last_name, date_of_birth, major, personal_number, grade):
        self.first_name = first_name
        self.last_name = last_name
        self.date_of_birth = date_of_birth
        self.major = major
        self.personal_number = personal_number
        self.grade = grade
        self.validate()

    def validate(self):
        errors = []

        if not (self.personal_number.isdigit() and len(self.personal_number) == 11):
            errors.append("Personal number must be exactly 11 digits.")

        try:
            dob = datetime.strptime(self.date_of_birth, "%Y-%m-%d").date()
            today = datetime.today().date()
            if dob >= today:
                errors.append("Date of birth cannot be today or in the future.")
        except ValueError:
            errors.append("Date of birth must be in YYYY-MM-DD format.")

        if errors:
            raise ValueError("; ".join(errors))