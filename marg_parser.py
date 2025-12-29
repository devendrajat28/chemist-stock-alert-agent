import pandas as pd

def parse_marg_stock(file_path):
    df = pd.read_csv(file_path)


    df.columns = [c.strip().lower() for c in df.columns]


    item_col = next(c for c in df.columns if "item" in c)
    qty_col = next(c for c in df.columns if "qty" in c or "quantity" in c)

    stock_summary = (
        df.groupby(item_col)[qty_col]
        .sum()
        .reset_index()
    )

    return stock_summary
