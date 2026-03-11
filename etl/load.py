import psycopg2

def load_data(df):
    conn = psycopg2.connect(
        database="salesdb",
        user="postgres",
        password="1234",
        host="localhost",
        port="5432"
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales(
        product TEXT,
        price FLOAT,
        quantity INT,
        total FLOAT
    )
    """)

    for _, row in df.iterrows():
        cursor.execute(
            "INSERT INTO sales VALUES (%s,%s,%s,%s)",
            (row["product"], row["price"], row["quantity"], row["total"])
        )

    conn.commit()
    conn.close()