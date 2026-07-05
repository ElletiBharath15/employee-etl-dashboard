from src.logger import logger
import pandas as pd


def extract_data(file_path):
    """
    Reads employee data from a CSV file.
    """
    try:
        df = pd.read_csv(file_path)
        logger.info("Data extracted successfully.")
        print("✅ Data extracted successfully!")
        return df

    except Exception as e:
        logger.error(f"Error while reading file: {e}")
        print(f"❌ Error while reading file: {e}")
        return None