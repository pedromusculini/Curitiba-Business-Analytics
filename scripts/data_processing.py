import pandas as pd
import os

def load_main_data(file_path):
    """Load and clean main World Bank data for Brazil."""
    df = pd.read_csv(file_path, skiprows=4)  # Skip metadata rows
    df = df.dropna(how='all')  # Remove empty rows
    df = df[df['Country Name'] == 'Brazil']  # Filter for Brazil
    return df

def load_metadata_country(file_path):
    """Load country metadata."""
    df = pd.read_csv(file_path)
    return df

def load_metadata_indicator(file_path):
    """Load indicator metadata."""
    df = pd.read_csv(file_path)
    return df

def load_google_trends(file_path):
    """Load Google Trends data."""
    df = pd.read_csv(file_path)
    print(f"Google Trends columns: {list(df.columns)}")  # Debug: print columns
    if len(df.columns) > 1 and 'Week' in df.columns or any('date' in col.lower() for col in df.columns):
        date_col = df.columns[0] if 'Week' in df.columns else [col for col in df.columns if 'date' in col.lower()][0]
        df[date_col] = pd.to_datetime(df[date_col], errors='coerce')
        df = df.dropna()
        df.rename(columns={date_col: 'Week'}, inplace=True)
    else:
        print("Google Trends file does not have expected date column. Skipping date conversion.")
    return df

def load_ibge_data(file_path):
    """Load IBGE Excel data."""
    try:
        df = pd.read_excel(file_path)
        df = df.dropna()
        return df
    except ImportError:
        print("openpyxl not installed. Install with: pip install openpyxl")
        return pd.DataFrame()  # Return empty DataFrame

def process_all_data(raw_dir=r'D:\analysis\Marketing PME\data\raw\\', processed_dir=r'D:\analysis\Marketing PME\data\processed\\'):
    """Process all data files and save cleaned versions."""
    os.makedirs(processed_dir, exist_ok=True)
    
    # Main data
    main_file = os.path.join(raw_dir, 'API_BRA_DS2_en_csv_v2_1045.csv')
    if os.path.exists(main_file):
        main_df = load_main_data(main_file)
        main_df.to_csv(os.path.join(processed_dir, 'main_data_clean.csv'), index=False)
        print("Main data processed.")
    
    # Metadata Country
    country_file = os.path.join(raw_dir, 'Metadata_Country_API_BRA_DS2_en_csv_v2_1045.csv')
    if os.path.exists(country_file):
        country_df = load_metadata_country(country_file)
        country_df.to_csv(os.path.join(processed_dir, 'metadata_country_clean.csv'), index=False)
        print("Country metadata processed.")
    
    # Metadata Indicator
    indicator_file = os.path.join(raw_dir, 'Metadata_Indicator_API_BRA_DS2_en_csv_v2_1045.csv')
    if os.path.exists(indicator_file):
        indicator_df = load_metadata_indicator(indicator_file)
        indicator_df.to_csv(os.path.join(processed_dir, 'metadata_indicator_clean.csv'), index=False)
        print("Indicator metadata processed.")
    
    # Google Trends
    trends_file = os.path.join(raw_dir, 'multiTimeline.csv')
    if os.path.exists(trends_file):
        trends_df = load_google_trends(trends_file)
        trends_df.to_csv(os.path.join(processed_dir, 'google_trends_clean.csv'), index=False)
        print("Google Trends data processed.")
    
    # IBGE
    ibge_file = os.path.join(raw_dir, 'tabela4714.xlsx')
    if os.path.exists(ibge_file):
        ibge_df = load_ibge_data(ibge_file)
        if not ibge_df.empty:
            ibge_df.to_csv(os.path.join(processed_dir, 'ibge_clean.csv'), index=False)
            print("IBGE data processed.")
        else:
            print("IBGE data not processed due to missing dependency.")
    
    print("All data processing completed. Check", processed_dir, "for files.")

if __name__ == "__main__":
    process_all_data()
    