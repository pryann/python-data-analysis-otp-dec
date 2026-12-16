import csv
from os import path


def read_csv(file_path):
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        print([row for row in reader])


if __name__ == "__main__":
    file_path = path.join("files", "employees-with-header.csv")
    read_csv(file_path)
