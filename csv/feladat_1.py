import csv
from os import path


def csv_to_dict(file_path):
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        columns = next(reader, None)

        for row in reader:
            yield dict(zip(columns, row))


def average_by_group(data, group_column, value_column):
    totals = {}
    for row in data:
        key = row[group_column]
        if key not in totals:
            totals[key] = {"sum": 0, "count": 0}
        totals[key]["sum"] += int(row[value_column])
        totals[key]["count"] += 1

    return {key: group["sum"] / group["count"] for key, group in totals.items()}


if __name__ == "__main__":
    file_path = path.join("files", "employees-with-header.csv")
    averages = average_by_group(csv_to_dict(file_path), "gender", "yearly_salary")
    for gender in sorted(averages):
        print(f"{gender}: {round(averages[gender])}")
