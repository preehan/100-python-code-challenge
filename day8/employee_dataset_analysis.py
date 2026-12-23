#Program that analyzes employee datasets to approach business questions
employees = [
    {"name": "Ali", "department": "IT", "salary": 80000},
    {"name": "Sara", "department": "HR", "salary": 60000},
    {"name": "Ahmed", "department": "IT", "salary": 95000},
    {"name": "Zara", "department": "Marketing", "salary": 70000},
    {"name": "Usman", "department": "HR", "salary": 65000},
    {"name": "Ayesha", "department": "Marketing", "salary": 85000}
]
total_salary=0

def display_employee_details(employee):
      print(f"Name: {employee['name']}, Salary: {employee['salary']}")

def calculate_average(total,count):
      return total/count

department_salary={}
department_count={}

#IT Employees
print("Employee details from IT department")
for employee in employees:
    total_salary+=employee["salary"]
    if employee["department"]=="IT":
        display_employee_details(employee)

#HR Employees
print("Employee details from HR department")
for employee in employees:
    if employee["department"]=="HR":
        display_employee_details(employee)

#Marketing Employees
print("Employee details from Marketing department")
for employee in employees:
    if employee["department"]=="Marketing":
        display_employee_details(employee)

#Calculate Average Salary
average_salary=calculate_average(total_salary,len(employees))
print(f"\nOverall Average Salary: {average_salary:.2f}")

#Calculate Department-wise average salaries
for employee in employees:
     department=employee["department"]
     salary=employee["salary"]

     if department not in department_salary:
          department_salary[department]=0
          department_count[department]=0
    
     department_salary[department]+=salary
     department_count[department]+=1

#Display department-wise averages
print("\n Department-wise Average Salaries:")
for department in department_salary:
     average=calculate_average(department_salary[department],department_count[department])
     print(f"{department}: {average:.2f}")
