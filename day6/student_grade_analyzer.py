#Student Grade Analyzer
marks = [85, 72, 45, 91, 58, 36, 67, 79, 95, 49]
passed=0
failed=0
student_grades=[]
for obt_marks in marks:
    if obt_marks>=80 and obt_marks<=100:
        passed+=1
        grade="A"
        student_grades.append(grade)
        print(f"Marks={obt_marks} | Student Grade={grade}")
    elif 70<=obt_marks<=79:
        passed+=1
        grade="B"
        student_grades.append(grade)
        print(f"Marks={obt_marks} |Student Grade={grade}")
    elif 60<=obt_marks<=69:
        passed+=1
        grade="C"
        student_grades.append(grade)
        print(f"Marks={obt_marks} | Student Grade={grade}")
    elif 50<=obt_marks<=59:
        passed+=1
        grade="D"
        student_grades.append(grade)
        print(f"Marks={obt_marks} | Student Grade={grade}")
    elif obt_marks<50:
        failed+=1
        grade="F"
        student_grades.append(grade)
        print(f"Marks={obt_marks} | Student Grade={grade}")

class_average=sum(marks)/len(marks)
print(f"Class Average={class_average:.2f} \n Passed Students={passed} \n Failed Students={failed} \n Student Grades={student_grades}")