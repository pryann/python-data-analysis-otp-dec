from os import path

import pandas as pd

from plotter import plot_revenue_by_category
from mailer import send_mail
from config import SMTP_CONFIG
from stats import revenue_by_category, filter_valid_orders


if __name__ == "__main__":
    xlsx_path = path.join("files", "webshop.xlsx")
    chart_path = path.join("files", "revenue_by_category.svg")

    orders = pd.read_excel(xlsx_path, sheet_name="orders")
    products = pd.read_excel(xlsx_path, sheet_name="products")

    by_category = revenue_by_category(filter_valid_orders(orders), products)

    plot_revenue_by_category(by_category, chart_path)

    send_mail(
        SMTP_CONFIG,
        "to@mail.com",
        "Revenue by category",
        "Hi,\n\nI attached the chart.\n\nBest,\nJohn",
        [chart_path],
    )

    print("mail sent")
