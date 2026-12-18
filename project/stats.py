def filter_valid_orders(orders):
    return orders[~orders["order_status"].isin(["cancelled", "returned"])]


def revenue_by_category(orders, products):
    df = orders.merge(products, on="product_id")
    by_category = df.groupby("category").agg(revenue=("item_total", "sum"))
    by_category["share"] = by_category["revenue"] / by_category["revenue"].sum() * 100
    return by_category.round(1).sort_values("revenue", ascending=False)
