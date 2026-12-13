import pandas as pd


def casing_spacing(file_path):
    """
    Cleans the 'City' column by removing leading/trailing whitespace and converting to title case.
    """
    df = pd.read_csv(file_path)
    df['City'] = df['City'].str.strip().str.title()
    return df


def turn_price_to_number(dataframe):
    """
    Cleans the 'Price' column by removing currency symbols and converting to numeric type.
    """
    df = dataframe
    df['Price'] = df['Price'].replace(r'\$', '', regex=True).replace('EGP', '', regex=True).str.strip()
    df['Price'] = pd.to_numeric(df['Price'])
    return df

def clean_date(dataframe):
    """
    Cleans the 'OrderDate' column by converting it to datetime format.
    """
    df = dataframe
    df['OrderDate'] = pd.to_datetime(df['OrderDate'].str.strip(), format='mixed', dayfirst=True, errors='coerce')
    return df

def handling_missing_values(dataframe):
    """
    Handles missing values in the DataFrame by replacing them with a default value.
    """
    df = dataframe
    df['City'] = df['City'].fillna('Unknown')
    df['Price'] = df['Price'].fillna(0)
    df['Quantity'] = df['Quantity'].fillna(0)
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
    df = casing_spacing(file_path)
    df = turn_price_to_number(df)
    df = clean_date(df)
    df = handling_missing_values(df)
    df = remove_duplicates(df)
    print("Data cleaning completed. Here's the cleaned DataFrame:")
    print(df)
    # Save the cleaned DataFrame to a new CSV file
    # df.to_csv("data/clean/cleaned_data.csv", index=False)

