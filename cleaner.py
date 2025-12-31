# cleaner.py
import pandas as pd
import re
from dateutil import parser
import os

def clean_csv():
    """
    Load raw CSV, extract deadlines from URLs, save cleaned CSV.
    """
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    RAW_CSV = os.path.join(BASE_DIR, "data", "raw", "scholarships.csv")
    CLEAN_CSV = os.path.join(BASE_DIR, "data", "clean", "scholarships_cleaned.csv")

    # Load CSV
    df = pd.read_csv(RAW_CSV)

    # Function to extract deadline from URL
    def extract_deadline(url):
        match = re.search(r'-([0-9]{1,2}[a-zA-Z]{3}[0-9]{4})', str(url))
        if match:
            try:
                return parser.parse(match.group(1), dayfirst=True)
            except:
                return pd.NaT
        return pd.NaT

    # Add deadline column
    df['deadline'] = df['link'].apply(extract_deadline)
    df['deadline'] = pd.to_datetime(df['deadline'], errors='coerce')

    # Ensure output directory exists
    os.makedirs(os.path.dirname(CLEAN_CSV), exist_ok=True)

    # Save cleaned CSV
    df.to_csv(CLEAN_CSV, index=False)
    print(f"Cleaned CSV saved at: {CLEAN_CSV}")
    return df
