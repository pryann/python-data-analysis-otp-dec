import csv
from os import path


def read_csv(file_path, skip_header=False):
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        if skip_header:
            next(reader, None)
            # yield columns
        yield from reader


if __name__ == "__main__":
    file_path = path.join("files", "employees-with-header.csv")
    file_gen = read_csv(file_path, True)
    # print(next(file_gen))
    # print(next(file_gen))
    # columns = next(file_gen)
    # print("columns: ", columns)
    for i in file_gen:
        print(i)
    # next(file_gen)
