from os import path

from openpyxl import Workbook, load_workbook


def read_xlsx(file_path):
    workbook = load_workbook(file_path)
    sheet = workbook.active
    headers = [cell.value for cell in sheet[1]]
    for row in sheet.iter_rows(min_row=2, values_only=True):
        yield dict(zip(headers, row))


if __name__ == "__main__":
    gen = read_xlsx(path.join("files", "employees-with-header.xlsx"))
    for row in gen:
        print(row)
