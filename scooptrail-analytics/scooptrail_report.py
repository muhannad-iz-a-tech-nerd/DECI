"""
scooptrail_report.py
Reads ScoopTrail's daily sales log and prints flavor summaries.
"""

import pandas as pd

DATA_FILE = "scooptrail_sales.csv"


def load_sales(path=DATA_FILE):
    return pd.read_csv(path)


def units_by_flavor(sales):
    return sales.groupby("flavor")["units_sold"].sum().sort_values(ascending=False)


def revenue_by_flavor(sales):
    return sales.groupby("flavor")["revenue_usd"].sum().sort_values(ascending=False)


def main():
    sales = load_sales()
    print("Rows and columns:", sales.shape)

    print("\n--- Units sold by flavor ---")
    print(units_by_flavor(sales))

    print("\n--- Revenue by flavor ---")
    print(revenue_by_flavor(sales))


if __name__ == "__main__":
    main()
