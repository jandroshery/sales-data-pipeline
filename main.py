from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

data = extract_data("data/sales.csv")
clean_data = transform_data(data)
load_data(clean_data)

print("ETL pipeline completed")