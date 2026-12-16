import csv
from os import path


def read_csv(file_path):
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        columns = next(reader, None)

        for row in reader:
            yield dict(zip(columns, row))


if __name__ == "__main__":
    file_path = path.join("files", "employees-with-header.csv")
    file_gen = read_csv(file_path)
    for i in file_gen:
        print(i)
