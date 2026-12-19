"""
Name: Ketan Sahu
Roll Number: 10668-3rd-Sem
Unit: 3
Question Number: 3.2
Title: University Employee & Payroll System
"""

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<8} {self.name:<18} {self.department:<15} "
                f"₹{self.calculate_salary():>10,.2f}")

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
        self.stipend = stipend
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

def main():
    employees = [
        FullTimeEmployee("E101", "Aarav Sharma", "IT", 30000, 6000, 3000, 2500),
        PartTimeEmployee("E102", "Riya Verma", "Library", 250, 60),
        Intern("E103", "Kabir Singh", "Research", 10000, 0.90),
        FullTimeEmployee("E104", "Meera Das", "Accounts", 28000, 5600, 2800, 1500),
    ]

    print("\nMONTHLY PAYROLL REPORT")
    print("-" * 65)
    print(f"{'ID':<8} {'NAME':<18} {'DEPARTMENT':<15} {'SALARY':>13}")
    print("-" * 65)
    total = 0
    for employee in employees:  # Polymorphism: same method, different salary rules
        print(employee.display_info())
        total += employee.calculate_salary()
    print("-" * 65)
    print(f"Total monthly expenditure: ₹{total:,.2f}")

if __name__ == "__main__":
    main()
