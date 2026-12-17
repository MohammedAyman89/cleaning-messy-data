import pandas as pd
from pathlib import Path

def casing_spacing(dataframe):
    """
    Cleans the 'City' column by removing leading/trailing whitespace and converting to title case.
    """
    df = dataframe
    df['City'] = df['City'].str.strip().str.title()
    return df


def turn_price_to_number(dataframe):
    """
    Cleans the 'Price' column by removing currency symbols and converting to numeric type.
    """
    df = dataframe
    df['Price'] = df['Price'].replace(r'[\$,]', '', regex=True).replace('EGP', '', regex=True).str.strip()
    df['Price'] = pd.to_numeric(df['Price'])
    return df

def clean_date(dataframe):
    """
    Cleans the 'OrderDate' column by converting it to datetime format, make the whole column in the same format and handle any errors by coercing them to NaT.
    """
    df = dataframe
    is_year_first = df['OrderDate'].str.strip().str.match(r'\d{4}[-/]', na=False)
    has_letters = df['OrderDate'].str.strip().str.contains(r'[a-zA-Z]', na=False)
    is_numeric = ~is_year_first & ~has_letters
    parsed_years_and_letters = pd.to_datetime(df['OrderDate'].where(has_letters | is_year_first), format='mixed', errors='coerce')
    parsed_other = pd.to_datetime(df['OrderDate'].where(is_numeric), format='mixed', dayfirst=True, errors='coerce')
    df['OrderDate'] = parsed_years_and_letters.combine_first(parsed_other)
    
    return df

def quantity_to_integer(dataframe):
    """
    Cleans the 'Quantity' column by converting it to integer type.
    """
    df = dataframe
    df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce').astype('Int64')
    return df

def remove_duplicates(dataframe):
    """
    Removes duplicate rows from the DataFrame.
    """
    df = dataframe
    df = df.drop_duplicates()
    return df

if __name__ == "__main__":
    file_path = "data/raw/messy-data.csv"
    
    # Clean the data step by step
    df = pd.read_csv(file_path)
    df = casing_spacing(df)
    df = turn_price_to_number(df)
    df = clean_date(df)
    df = quantity_to_integer(df)
    df = remove_duplicates(df)
    Path("data/clean").mkdir(parents=True, exist_ok=True)
    print("Data cleaning completed. Here's the cleaned DataFrame:")
    # Save the cleaned DataFrame to a new Parquet file
    df.to_parquet("data/clean/cleaned_data.parquet", index=False)


    read_parquet = pd.read_parquet("data/clean/cleaned_data.parquet")
    for column in read_parquet.columns:
        print(f"Column: {column}")
        print(f"Data type: {read_parquet[column].dtype}")
        print(f"Missing values: {read_parquet[column].isna().sum()}")
        print("-" * 40)
        
    IDs = [1002, 1005, 1007]
    for ID in IDs:
        print(f"Rows with ID {ID}:")
        print(read_parquet[read_parquet['OrderID'] == ID]['OrderDate'])
    
    # The whole row duplicates count
    print(f"Duplicate rows count: {read_parquet.duplicated().sum()}")


