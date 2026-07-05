print("🔥 MAIN.PY EXECUTING")

from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.report import generate_report


def main():

    file_path = "data/raw/employees.csv"

    # Extract
    df = extract_data(file_path)

    if df is None:
        print("❌ Extraction failed")
        return

    # 🔥 RAW duplicate count (before cleaning)
    duplicate_removed = df.duplicated().sum()
    duplicate_removed = df.duplicated(subset=df.columns.drop("ID")).sum()

    # Transform
    cleaned_df = transform_data(df)

    # Load
    load_data(cleaned_df)

    # Report (ONLY CLEAN DATA)
    generate_report(cleaned_df, duplicate_removed)
    print("\nFinal Cleaned Data:\n")
    print(cleaned_df)


if __name__ == "__main__":
    main()