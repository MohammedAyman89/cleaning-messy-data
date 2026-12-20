# Project Name
Cleaning Messy Data: The project is about reading messy data analyze it then cleaning it using python script

## Project Structure

cleaning-messy-data/
├── data/                   # Raw and processed datasets
│   ├── clean/              #Created to handle output
│   └── raw/
│       ├── messy-data.csv  #Input data
├── src/                    # Core application source code
│   ├── inspect_data.py     # Used for investigate the data before working on it
│   └── clean_data.py       # code for cleaning the data
├── .gitignore              # Files excluded from version control
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation

## Prerequisties 
* Python 3.14.4

## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/MohammedAyman89/cleaning-messy-data.git
    ```

2. Install dependancies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage 
Run the main script:
```bash 
python3 src/clean_data.py
```

## Output
A parquet file for the cleaned data from the python code following those cleaning steps:
    - casing_spacing
    - turn_price_to_number
    - clean_date
    - quantity_to_integer
    - remove_duplicates

