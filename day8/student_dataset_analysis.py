students = [
    {"name": "Ali", "age": 21, "marks": 85},
    {"name": "Sara", "age": 22, "marks": 72},
    {"name": "Ahmed", "age": 20, "marks": 45},
    {"name": "Zara", "age": 21, "marks": 91},
    {"name": "Usman", "age": 23, "marks": 58}
]
failed_students=[]
total_marks=0
average=0
highest_marks=0
top_student="null"
passed_count=0
failed_count=0
for student in students:
    print(student["name"])
    total_marks+=student["marks"]
    if student["marks"]>highest_marks:
        highest_marks=student["marks"]
        top_student=student["name"]
    if student["marks"]>=50:
        passed_count+=1
    else:
        failed_count+=1
        failed_students.append(student["name"])
average=total_marks/len(students)
print(f"Average={average} \n student {top_student} scored the highest marks {highest_marks} \n passed students={passed_count} \n failed students={failed_count} \n Failed Students are={failed_students}")