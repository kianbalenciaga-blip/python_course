
#کیان گلدوزیان
def calculate_average(grades):
    total = sum(grades)
    count = len(grades)
    average = total / count
    return average
num_courses = int(input("Tedad doroos ra vared konid: "))
grades = []
for i in range(num_courses):
    grade = float(input(f"Nomre dars {i+1} ra vared konid: "))
    grades.append(grade)
avg = calculate_average(grades)
print(f"\nMiyangin nomreha: {avg:.2f}")
if avg >= 17:
    print("Sathe shoma: Aali ✅")
elif avg >= 12:
    print("Sathe shoma: Ghabool ☑️")
else:
    print("Sathe shoma: Mashroot ❌")