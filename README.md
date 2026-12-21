# Cleaning Messy Data
The project solves a problem of messy data in data/raw/messy-data.csv, read first using src/inspect_data.py, then cleaned using src/clean_data.py to solve messy data issues and output it to a parquet file in data/clean/cleaned_data.parquet
## Project Structure
```text
cleaning-messy-data/
├── data/                   # Raw and processed datasets
│   ├── clean/              # Created to handle output
│   └── raw/
│       └── messy-data.csv  # Input data
├── src/                    # Core application source code
│   ├── inspect_data.py     # Used for investigate the data before working on it
│   └── clean_data.py       # code for cleaning the data
├── .gitignore              # Files excluded from version control
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Prerequisites 
* Python 3.14.4
* Git
* Python3-venv
## Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/MohammedAyman89/cleaning-messy-data.git
    cd cleaning-messy-data
    ```

2. Install dependencies:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt  # -r tells pip to read and install all the packages listed inside the specified file instead of installing a single package named "requirements.txt".
    ```

## Usage 
Run the main script from the main path:
```bash 
python3 src/clean_data.py
```

## Output
```text
A parquet file for the cleaned data from the python code will output in /data/clean/ following those cleaning steps:
    - casing_spacing
    - turn_price_to_number
    - clean_date
    - quantity_to_integer
    - remove_duplicates
```
