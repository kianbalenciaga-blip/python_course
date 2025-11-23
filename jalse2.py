# کیان گلدوزیان
def calculate_student_gpa(student):
    grades = student["grades"]
    if len(grades) == 0:
        return 0
    min = sum(grades) / len(grades)
    return min

students_list = [
    {"student_id": 1, "name": "Ali", "grades": [18, 14, 20]},
    {"student_id": 2, "name": "reza", "grades": [15, 17, 16.5]},
    {"student_id": 3, "name": "Kian", "grades": [19, 18.5, 20]}
]

for student in students_list:
    avg = calculate_student_gpa(student)
    print(f"Esm: {student['name']} | Miyangin: {avg:.2f}")

print("\nMiyangin anjam shod! ")