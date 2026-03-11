def transform_data(df):
    df = df.dropna()
    df["total"] = df["price"] * df["quantity"]
    return df