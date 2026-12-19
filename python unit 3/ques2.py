#Employee Salary Using Inheritance
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        hra = self.salary * 0.20
        da = self.salary * 0.10
        total = self.salary + hra + da
        print("Total Salary:", total)


e = FullTimeEmployee("Aman", 20000)
e.display()
e.calculate_salary()