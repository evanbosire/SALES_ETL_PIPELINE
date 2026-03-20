import pandas as pd



def transform_data(df):
    # convert all the column names into lower case and remove extra spaces before and after the names
    df.columns = df.columns.str.lower().str.strip() 

    # removes duplicate/same records from the dataFrame
    df = df.drop_duplicates()

    # fill NaN with Unknown to handle the missing names
    df['name'] = df.name.fillna('Unknown')

    # fill NaN amount with the mean of the amount column to handle the missing values
    df['amount'] = df.amount.fillna(df['amount'].mean())

    # replaces NaN in the date column with a specific date to handle the missing values
    df['date'] = df.date.fillna('2026-01-01')

    # convert the amount column to numeric, if there are any non-numeric values, they will be replaced with NaN
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce') 

    # convert the quantity column to numeric, if there are any non-numeric values, they will be replaced with NaN, then fill NaN with 0 and convert the column to integer type
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(0).astype(int)

    # convert the date column to datetime format, if there are any non-date values, they will be replaced with NaT (Not a Time) and then we can check how many NaT values are there in the date column  
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # filter out the records where the amount is less than or equal to 0, as they are not valid sales records
    df = df[df['amount'] > 0]

    # create a new column total_price by multiplying the amount and quantity columns, and round the total_price to 2 decimal places
    df['total_price'] = df['amount'] * df['quantity'].round(2)

    # Add metadata column
    df['processed_at'] = pd.Timestamp.now()

    return df


"""
if __name__ == "__main__":
    raw_df = extract_data_from_csv()
    transformed_data = transform_data(raw_df)
    print(f"Transformed {len(transformed_data)} records successfully")
    print(transformed_data.head(10))
"""