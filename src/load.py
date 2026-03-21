from sqlalchemy import create_engine
import pandas as pd


"""
def load_data(df, output_file):
    Load the cleaned and transformed data into a new CSV file.
    
    Parameters:
    df (pandas.DataFrame): The cleaned and transformed DataFrame to be loaded.
    output_file (str): The path to the output CSV file where the data will be saved.
    
    Returns:
    None
    
    df.to_csv(output_file, index=False)
    print(f"Data saved to {output_file}")

"""

def load_data(df):
    # DB connection credentials
    db_username = 'postgres'
    db_password = 'Evan1977'
    db_host = 'localhost'
    db_port = '5432'
    db_database = 'sales_db'


    try:
        # create connection engine

        engine = create_engine(
            f"postgresql://{db_username}:{db_password}@{db_host}:{db_port}/{db_database}"
        )

        # load data into postgresql
        df.to_sql(
            name="sales_cleaned",
            con=engine,
            if_exists="append",
            index=False
        )

        print("Data Loaded Successfully into PostgreSql DB.")

    except Exception as e:
        print(f"Error loading data to database: {e}")