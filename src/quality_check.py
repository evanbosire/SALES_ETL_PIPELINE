import pandas as pd
import logging
import os

def check_data_quality(df):
    """
    Performs data quality checks on the dataframe and logs results.
    """
    logger = logging.getLogger()  # Uses the same logger from utils.py

    logger.info("=====* DATA QUALITY CHECK START *=====")
    logger.info(f"Total rows: {df.shape[0]}, Total columns: {df.shape[1]}")

    # 1️ Missing values
    missing = df.isna().sum()
    for col, count in missing.items():
        if count > 0:
            logger.warning(f"Column '{col}' has {count} missing values")
        else:
            logger.info(f"Column '{col}' has no missing values")

    # 2️ Duplicates
    dup_count = df.duplicated().sum()
    if dup_count > 0:
        logger.warning(f"There are {dup_count} duplicate rows")
    else:
        logger.info("No duplicate rows found")

    # 3️ Numeric columns stats
    numeric_cols = df.select_dtypes(include='number').columns
    for col in numeric_cols:
        stats = df[col].describe()
        logger.info(f"Stats for '{col}': min={stats['min']}, max={stats['max']}, mean={stats['mean']:.2f}")

    # 4️ Check non-positive numeric values
    for col in numeric_cols:
        non_positive = (df[col] <= 0).sum()
        if non_positive > 0:
            logger.warning(f"Column '{col}' has {non_positive} non-positive values")
    
    # 5️ Categorical columns unique values
    categorical_cols = df.select_dtypes(include='object').columns
    for col in categorical_cols:
        unique_vals = df[col].unique()
        logger.info(f"Column '{col}' has {len(unique_vals)} unique values: {unique_vals}")

    # 6️ Date column check
    date_cols = df.select_dtypes(include='datetime').columns
    for col in date_cols:
        nat_count = df[col].isna().sum()
        if nat_count > 0:
            logger.warning(f"Column '{col}' has {nat_count} NaT values")
        else:
            logger.info(f"Column '{col}' has no NaT values")
    
    logger.info("=====* DATA QUALITY CHECK END *=====\n")