# %%
from os import path

import pandas as pd

# %%
FILE = path.join("files", "webshop.xlsx")

orders_df = pd.read_excel(FILE, sheet_name="orders")
print(len(orders_df))
