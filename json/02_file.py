from json import dump, load
from os import path


def fetch_items(file_path):
    with open(file_path, "r", encoding="UTF-8") as f:
        return load(f)


def write_to_json(file_path, data):
    with open(file_path, "w", encoding="UTF-8") as f:
        dump(data, f)


if __name__ == "__main__":
    data = fetch_items(path.join("files", "employees.json"))
    print(data)
    print(type(data))

    to_file = [
        {
            "id": 1001,
            "first_name": "Jayne",
            "last_name": "Burchmore",
            "email": "jburchmore0@unicef.org",
            "gender": "Female",
            "yearly_salary": 78395,
            "years_of_experience": 23,
        },
        {
            "id": 1002,
            "first_name": "Anna",
            "last_name": "De Paoli",
            "email": "adepaoli1@t.co",
            "gender": "Female",
            "yearly_salary": 102972,
            "years_of_experience": 28,
        },
    ]

    write_to_json(path.join("files", "employee_backup.json"), to_file)
