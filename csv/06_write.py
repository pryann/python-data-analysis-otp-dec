import csv
from decimal import Decimal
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


def create_stat(data, column_name):
    stat = {"min": None, "max": None, "sum": None, "avg": None, "count": 0}
    # i na real app use try block, the float conversion can throw error
    # use Decimal  if U  want to store the concrete value
    converted_values = [Decimal(item[column_name]) for item in data]
    if converted_values:
        stat["min"] = min(converted_values)
        stat["max"] = max(converted_values)
        stat["sum"] = sum(converted_values)
        stat["count"] = len(converted_values)
        stat["avg"] = stat["sum"] / stat["count"]
    return stat


def write_to_csv(file_path, data):
    if not data:
        return
    with open(file_path, "w") as f:
        columns = list(data[0].keys())
        csv_writer = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        csv_writer.writeheader()
        csv_writer.writerows(data)


if __name__ == "__main__":
    # read
    file_path = path.join("files", "employees-with-header.csv")
    required_fields = ["yearly_salary", "years_of_experience"]
    file_gen = read_csv(file_path, required_fields)
    data = [i for i in file_gen]
    # create stats
    yearly_salary_stat = create_stat(data, "yearly_salary")
    years_of_experience_stat = create_stat(data, "years_of_experience")
    # write
    stat_file = path.join("files", "stat.csv")
    write_to_csv(stat_file, [yearly_salary_stat, years_of_experience_stat])
    # print(0.1 + 0.2 == 0.3)
    # print(0.1 + 0.2)
