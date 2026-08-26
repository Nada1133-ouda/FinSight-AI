import pandas as pd

DATA_FILE = "sample_financial_data.csv"


def load_data():
    return pd.read_csv(DATA_FILE)


def revenue_by_quarter(df):
    result = df.groupby("quarter")["revenue"].sum().reset_index()
    return result


def profit_by_quarter(df):
    df = df.copy()
    df["profit"] = df["revenue"] - df["cost"]
    result = df.groupby("quarter")["profit"].sum().reset_index()
    return result


def top_product_by_revenue(df, quarter=None):
    if quarter:
        df = df[df["quarter"] == quarter]
    grouped = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    return grouped.index[0], grouped.iloc[0]


def compare_quarters(df, q1, q2, metric="revenue"):
    v1 = df[df["quarter"] == q1][metric].sum()
    v2 = df[df["quarter"] == q2][metric].sum()
    if v1 == 0:
        return v1, v2, None
    growth_pct = round(((v2 - v1) / v1) * 100, 2)
    return v1, v2, growth_pct


def profit_margin_by_product(df):
    df = df.copy()
    df["profit"] = df["revenue"] - df["cost"]
    grouped = df.groupby("product").agg({"revenue": "sum", "profit": "sum"})
    grouped["margin_pct"] = round((grouped["profit"] / grouped["revenue"]) * 100, 2)
    return grouped.reset_index()


if __name__ == "__main__":
    df = load_data()

    print("=" * 60)
    print("Revenue by Quarter")
    print("=" * 60)
    print(revenue_by_quarter(df).to_string(index=False))

    print("\n" + "=" * 60)
    print("Profit by Quarter")
    print("=" * 60)
    print(profit_by_quarter(df).to_string(index=False))

    print("\n" + "=" * 60)
    print("Top Product Overall")
    print("=" * 60)
    product, revenue = top_product_by_revenue(df)
    print(f"{product}: ${revenue:,.0f}")

    print("\n" + "=" * 60)
    print("Q1 vs Q4 Revenue Growth")
    print("=" * 60)
    v1, v2, growth = compare_quarters(df, "Q1", "Q4", "revenue")
    print(f"Q1: ${v1:,.0f}  ->  Q4: ${v2:,.0f}  ({growth}% growth)")

    print("\n" + "=" * 60)
    print("Profit Margin by Product")
    print("=" * 60)
    print(profit_margin_by_product(df).to_string(index=False))
