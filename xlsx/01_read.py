from os import path

import openpyxl


def read_xlsx_file(file_path, skip_rows=0):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook.active
    rows = sheet.iter_rows(values_only=True)
    return list(rows)[skip_rows:]


if __name__ == "__main__":
    f = path.join("files", "employees-with-header.xlsx")
    print(read_xlsx_file(f, 3))
