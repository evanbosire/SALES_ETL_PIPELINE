
def load_data(df, output_file):
    """
    Load the cleaned and transformed data into a new CSV file.
    
    Parameters:
    df (pandas.DataFrame): The cleaned and transformed DataFrame to be loaded.
    output_file (str): The path to the output CSV file where the data will be saved.
    
    Returns:
    None
    """
    df.to_csv(output_file, index=False)
    print(f"Data saved to {output_file}")