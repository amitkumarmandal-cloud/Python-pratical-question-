# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 3 | Question: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id:<8} {self.name:<16} {self.department:<14} "
              f"Rs. {self.calculate_salary():,.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Riya", "IT", 30000, 6000, 3000, 2000),
    PartTimeEmployee("E102", "Rahul", "Support", 500, 40),
    Intern("E103", "Neha", "HR", 10000, 0.9)
]

print("EMPLOYEE MONTHLY PAYROLL")
print(f"{'ID':<8} {'Name':<16} {'Department':<14} Salary")
print("-" * 60)
for employee in employees:
    employee.display_info()

total = sum(employee.calculate_salary() for employee in employees)
print("-" * 60)
print(f"Total monthly expenditure: Rs. {total:,.2f}")
