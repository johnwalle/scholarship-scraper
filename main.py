# main.py
from scrapers.site1_scraper import Site1Scraper
from cleaners.clean_scholarships import clean_data
import os


def main():
    print("Starting scholarship scraper...\n")

    # Initialize scraper
    scraper = Site1Scraper()
    
    # Run scraper and get raw data
    raw_data = scraper.run()

    if not raw_data:
        print("No scholarships found. Exiting...")
        return

    # Clean and save the data
    # Ensure the output directory exists
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    clean_dir = os.path.join(BASE_DIR, "data", "clean")
    os.makedirs(clean_dir, exist_ok=True)

    # Run the cleaner, which now also extracts deadlines and saves CSV
    df_cleaned = clean_data(raw_data)
    
    print("\nScraping complete!")
    print(f"Cleaned data saved with {len(df_cleaned)} scholarships.")

if __name__ == "__main__":
    main()
