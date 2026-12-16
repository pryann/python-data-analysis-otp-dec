import csv
from decimal import Decimal
from os import path


def csv_to_dict(file_path):
    with open(file_path, "r") as f:
        reader = csv.reader(f)
        columns = next(reader, None)

        for row in reader:
            yield dict(zip(columns, row))


def summarize_by_group(data, group_column, value_column, id_column):
    stats = {}
    max_item = {"id": None, "value": None}

    for row in data:
        value = Decimal(row[value_column])
        key = row[group_column]
        if key not in stats:
            stats[key] = {"count": 0, "sum": Decimal(0)}
        stats[key]["count"] += 1
        stats[key]["sum"] += value

        if max_item["value"] is None or value > max_item["value"]:
            max_item = {"id": row[id_column], "value": value}

    return stats, max_item


if __name__ == "__main__":
    file_path = path.join("files", "webshop_orders.csv")
    stats, max_item = summarize_by_group(csv_to_dict(file_path), "order_status", "item_total", "order_id")

    for status in sorted(stats):
        group = stats[status]
        print(f"{status:<11} {group['count']:>5} db {round(group['sum'], 2):>12}")

    print(f"Legnagyobb tétel: {max_item['id']} ({max_item['value']})")
