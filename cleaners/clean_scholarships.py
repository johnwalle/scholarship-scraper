# cleaners/clean_scholarships.py
import pandas as pd
import re
from dateutil import parser
import os

def clean_data(raw_data):
    """
    Cleans raw scholarship data, extracts deadlines, saves CSV,
    and returns the cleaned DataFrame.
    """
    # Convert list of dicts to DataFrame if needed
    if isinstance(raw_data, list):
        df = pd.DataFrame(raw_data)
    else:
        df = raw_data.copy()

    # Clean column names and string values
    df.columns = df.columns.str.strip()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Extract deadline from URL
    def extract_deadline(url):
        match = re.search(r'-([0-9]{1,2}[a-zA-Z]{3}[0-9]{4})', str(url))
        if match:
            try:
                return parser.parse(match.group(1), dayfirst=True)
            except:
                return pd.NaT
        return pd.NaT

    df['deadline'] = df['link'].apply(extract_deadline)
    df['deadline'] = pd.to_datetime(df['deadline'], errors='coerce')

    # Ensure output directory exists
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    CLEAN_CSV = os.path.join(BASE_DIR, "data", "clean", "scholarships_cleaned.csv")
    os.makedirs(os.path.dirname(CLEAN_CSV), exist_ok=True)

    # Save cleaned CSV
    df.to_csv(CLEAN_CSV, index=False)
    print(f"Cleaned data saved at: {CLEAN_CSV}")

    # Return the cleaned DataFrame
    return df
