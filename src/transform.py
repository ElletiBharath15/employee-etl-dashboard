from src.logger import logger
import pandas as pd


def transform_data(df):
    """
    Cleans and transforms employee data.
    """

    # Start Transformation
    logger.info("Starting data transformation...")
    print("\nStarting data transformation...")

    # Count duplicate records
    duplicate_count = df.duplicated().sum()

    # Remove duplicate rows
    # Count duplicates (ignore ID column)
    duplicate_count = df.duplicated(subset=df.columns.drop("ID")).sum()

    # Remove duplicates (ignore ID column)
    df = df.drop_duplicates(subset=df.columns.drop("ID"))
    logger.info(f"{duplicate_count} duplicate record(s) removed.")

    # Count missing values before filling
    missing_age = df["Age"].isnull().sum()
    missing_salary = df["Salary"].isnull().sum()

    # Fill missing Age with average Age
    df["Age"] = df["Age"].fillna(df["Age"].mean())

    # Fill missing Salary with average Salary
    df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

    logger.info(
        f"Missing values handled. "
        f"Age: {missing_age}, Salary: {missing_salary}"
    )

    # Convert Age to Integer
    df["Age"] = df["Age"].astype(int)

    # Convert Salary to Integer
    df["Salary"] = df["Salary"].astype(int)

    logger.info("Age and Salary converted to integer.")

    # Finish Transformation
    print("✅ Data transformed successfully!")
    logger.info("Data transformation completed successfully.")

    return df