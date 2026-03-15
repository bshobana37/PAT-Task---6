class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary


# Regular Employee
class RegularEmployee(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


# Contract Employee
class ContractEmployee(Employee):
    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


# Manager
class Manager(Employee):
    def __init__(self, name, salary, allowance):
        super().__init__(name, salary)
        self.allowance = allowance

    def calculate_salary(self):
        return self.salary + self.allowance


# Creating objects
emp1 = RegularEmployee("John", 30000, 5000)
emp2 = ContractEmployee("Alice", 500, 40)
emp3 = Manager("David", 50000, 10000)

# Demonstrating polymorphism
employees = [emp1, emp2, emp3]

for emp in employees:
    print(emp.name, "Salary:", emp.calculate_salary())
