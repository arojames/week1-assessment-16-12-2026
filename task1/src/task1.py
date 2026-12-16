from pathlib import Path
import csv

DATA = Path(__file__).resolve().parents[1] / "data" / "employees.csv"

def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)
    if "cap" in options:
        result = min(result, options["cap"])
    return result

class InvalidSalaryError(Exception):
    """Raised when an employee salary is negative."""

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"Manager: {self.name}, Salary: {self.salary}, Team size: {self.team_size}"

def load_employees():
    with DATA.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    employees = load_employees()
    above_50000 = [e["name"] for e in employees if int(e["salary"]) > 50000]
    raised_salaries = list(map(lambda e: int(e["salary"]) * 1.10, employees))
    chennai = list(filter(lambda e: e["city"] == "Chennai", employees))
    print("Bonus example:", bonus(50000, 0.1, 1000, 500, cap=6000))
    print("Above 50000:", above_50000)
    print("10% raise:", [round(x, 2) for x in raised_salaries])
    print("Chennai:", [e["name"] for e in chennai])

    try:
        Employee("Test", -500)
    except InvalidSalaryError as exc:
        print(f"Error: {exc}")
    finally:
        print("Transaction finished")

    # Demonstrate continue (skip 0) and break (stop at first salary > 85000).
    sample_salaries = [30000, 0, 52000, 90000, 68000]
    for salary in sample_salaries:
        if salary == 0:
            continue
        if salary > 85000:
            print("Stopped at salary above 85000:", salary)
            break

    manager = Manager("Arun", 80000, 5)
    print(manager.get_details())

if __name__ == "__main__":
    main()
