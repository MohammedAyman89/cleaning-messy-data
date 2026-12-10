import pandas as pd

def inspect_csv(file_path):
    """
    Inspects a CSV file and prints basic information about its contents.

    Parameters:
    file_path (str): The path to the CSV file to be inspected.
    """
    try:
        # Read the CSV file into a DataFrame
        df = pd.read_csv(file_path)

        # Print basic information about the DataFrame
        print(f"File: {file_path}")
        #the shape
        print(f"Shape: {df.shape}")
        #shape of rows and columns
        print(f"Number of rows: {df.shape[0]}")
        print(f"Number of columns: {df.shape[1]}")
        #The columns types
        print("\nData types:")
        print(df.dtypes)
        #The count of missing values per column
        print("\nMissing values per column:")
        print(df.isna().sum())
        #The count of duplicate rows
        print("\nDuplicate rows:")
        print(df.duplicated().sum())
        
    except Exception as e:
        print(f"An error occurred while inspecting the CSV file: {e}")
        
print(inspect_csv("messy-data.csv"))  
        
        
