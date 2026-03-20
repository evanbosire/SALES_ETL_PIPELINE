from extract import extract_data_from_csv
from transform import transform_data
from load import load_data
from utils import setup_logger
from quality_check import check_data_quality

import logging

# Setup logging
setup_logger()


try:
    output_path = "../data/processed/sales_cleaned.csv"
    df = extract_data_from_csv()
    cleaned_df = transform_data(df)

    check_data_quality(cleaned_df) 
    
    load_data(cleaned_df, output_path)

    logging.info("Pipeline executed successfully")

except Exception as e:
    logging.error(f"Pipeline failed: {e}")
