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


def filter_seniors(data, min_experience, min_salary):
    for row in data:
        if int(row["years_of_experience"]) > min_experience and int(row["yearly_salary"]) > min_salary:
            yield row


def write_to_csv(file_path, data, columns):
    with open(file_path, "w", newline="") as f:
        csv_writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        csv_writer.writeheader()
        csv_writer.writerows(data)


if __name__ == "__main__":
    source_file = path.join("files", "employees-with-header.csv")
    target_file = path.join("files", "senior_employees.csv")
    output_columns = ["id", "first_name", "last_name", "yearly_salary"]
    required_columns = output_columns + ["years_of_experience"]

    seniors = filter_seniors(read_csv(source_file, required_columns), 10, 150_000)
    sorted_seniors = sorted(seniors, key=lambda row: int(row["yearly_salary"]), reverse=True)
    write_to_csv(target_file, sorted_seniors, output_columns)
