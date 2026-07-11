import csv


file_name = "students.csv"

students = [
    {'id': 8, 'name': 'Nika', 'age': 19, 'grade': 'B', 'subject_name': 'Physic', 'mark': 87},
    {'id': 19, 'name': 'Nuca', 'age': 18, 'grade': 'B', 'subject_name': 'Mathematic', 'mark': 84},
    {'id': 11, 'name': 'Archil', 'age': 21, 'grade': 'C', 'subject_name': 'Mathematic', 'mark': 74},
    {'id': 25, 'name': 'Nino', 'age': 20, 'grade': 'A', 'subject_name': 'Informatic', 'mark': 95},
    {'id': 22, 'name': 'Giga', 'age': 20, 'grade': 'A', 'subject_name': 'Biology', 'mark': 81},
    {'id': 31, 'name': 'Lana', 'age': 22, 'grade': 'B', 'subject_name': 'Geography', 'mark': 88},
    {'id': 3, 'name': 'Nino', 'age': 23, 'grade': 'B', 'subject_name': 'Informatic', 'mark': 85},
]


# CSV ფაილის შექმნა და მონაცემების ჩაწერა
def create_csv():
    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "id", "name", "age", "grade", "subject_name", "mark"
        ])
        writer.writeheader()

        for student in sorted(students, key=lambda x: x["id"]):
            writer.writerow(student)


# 1. სტუდენტის დამატება
def add_student(student):
    data = read_students()
    data.append(student)

    data = sorted(data, key=lambda x: int(x["id"]))

    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


# 2. ყველა ან კონკრეტული სტუდენტის წაკითხვა
def read_students(student_id=None):
    with open(file_name, "r") as file:
        reader = csv.DictReader(file)

        students = list(reader)

        if student_id:
            return [
                student for student in students
                if student["id"] == str(student_id)
            ]

        return students


# 3. საშუალო ქულის დათვლა საგნების მიხედვით
def average_mark_by_subject():
    data = read_students()

    subjects = {}

    for student in data:
        subject = student["subject_name"]
        mark = int(student["mark"])

        if subject not in subjects:
            subjects[subject] = []

        subjects[subject].append(mark)

    for subject, marks in subjects.items():
        print(f"{subject}: {sum(marks) / len(marks):.2f}")


# 4. სტუდენტის ქულის განახლება
def update_mark(student_id, subject, new_mark):
    data = read_students()

    for student in data:
        if student["id"] == str(student_id) and student["subject_name"] == subject:
            student["mark"] = str(new_mark)

    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


# 5. ახალი სტუდენტის დამატება
new_student = {
    'id': 5,
    'name': 'Demetre',
    'age': 18,
    'grade': 'A',
    'subject_name': 'Informatic',
    'mark': 94
}


# create_csv()
