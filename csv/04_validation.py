import csv
from os import path


def validate_columns(file_columns, required_columns):
    missing_columns = [col for col in required_columns if col not in file_columns]
    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")
    return [file_columns.index(col) for col in required_columns]


def read_csv(file_path, required_columns):
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        columns = next(reader, None)
        data_indexes = validate_columns(columns, required_columns)

        for row in reader:
            filtered_rows = [row[i] for i in data_indexes]
            yield dict(zip(required_columns, filtered_rows))


if __name__ == "__main__":
    file_path = path.join("files", "employees-with-header.csv")
    required_fields = ["yearly_salary", "years_of_experience"]
    file_gen = read_csv(file_path, required_fields)
    for i in file_gen:
        print(i)
