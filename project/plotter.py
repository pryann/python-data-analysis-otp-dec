from matplotlib import pyplot as plt


def plot_revenue_by_category(by_category, chart_path):
    revenue = by_category["revenue"].sort_values()
    plt.barh(revenue.index, revenue.values / 1_000_000, color="#2A9D8F")
    plt.title("Revenue by category")
    plt.xlabel("Revenue (million USD)")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(chart_path)
