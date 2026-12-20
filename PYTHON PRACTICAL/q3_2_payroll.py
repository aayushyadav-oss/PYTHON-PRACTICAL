# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 3 | Question: 3.2
# University Employee & Payroll System (Inheritance + Polymorphism)


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=20, da_pct=10, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return super().display_info() + f"{'Full-Time':<12}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return super().display_info() + f"{'Part-Time':<12}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)   # attendance factor

    def display_info(self):
        return super().display_info() + f"{'Intern':<12}"


def main():
    staff = [
        FullTimeEmployee(1, "Dr. Sharma", "Physics", 60000, 20, 10, 5000),
        FullTimeEmployee(2, "Prof. Iyer", "Maths", 55000, 20, 10, 3000),
        PartTimeEmployee(3, "Neha", "Library", 400, 80),
        PartTimeEmployee(4, "Karan", "Admin", 350, 65),
        Intern(5, "Riya", "Computer", 12000, 92),
        Intern(6, "Aman", "Chemistry", 10000, 75),
    ]
    print("=" * 56)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<12}{'Salary':>10}")
    print("=" * 56)
    total = 0
    for emp in staff:                          # polymorphism
        sal = emp.calculate_salary()
        total += sal
        print(emp.display_info() + f"{sal:>10.2f}")
    print("-" * 56)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<44}{total:>10.2f}")


if __name__ == "__main__":
    main()
