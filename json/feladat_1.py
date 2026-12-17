import csv
from json import dump
from os import path

NUMERIC_COLUMNS = ("id", "yearly_salary", "years_of_experience")


def csv_to_dict(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            for column in NUMERIC_COLUMNS:
                row[column] = int(row[column])
            yield row


def write_to_json(file_path, data):
    with open(file_path, "w", encoding="UTF-8") as f:
        dump(data, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    source = path.join("files", "employees-with-header.csv")
    target = path.join("files", "employees_converted.json")

    employees = list(csv_to_dict(source))
    write_to_json(target, employees)
    print(f"{len(employees)} munkatárs kiírva: {target}")
