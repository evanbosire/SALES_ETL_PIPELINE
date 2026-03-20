import pandas as pd
import os

def extract_data_from_csv():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, 'data', 'raw', 'sales_raw_1000.csv')
    df = pd.read_csv(file_path, delimiter=',')
    print(f"Extracted {len(df)} records")

    return df



"""
if __name__ == "__main__":
    df = extract_data_from_csv()
    print(df.head(10))

"""



