from json import load
from os import path


def fetch_items(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        return load(f)


def top_earners(employees, count=5):
    return sorted(employees, key=lambda e: e["yearly_salary"], reverse=True)[:count]


if __name__ == "__main__":
    employees = fetch_items(path.join("files", "employees.json"))

    for employee in top_earners(employees):
        name = f"{employee['first_name']} {employee['last_name']}"
        print(f"{name}: {employee['yearly_salary']}")
