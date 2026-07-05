from src.logger import logger


def generate_report(df, duplicate_removed=0):
    """
    Generates a summary report of the cleaned data.
    """

    print("\n========== DATA VALIDATION REPORT ==========")

    print(f"Total Records       : {len(df)}")
    print(f"Duplicate Removed   : {duplicate_removed}")
    print(f"Missing Age         : {df['Age'].isnull().sum()}")
    print(f"Missing Salary      : {df['Salary'].isnull().sum()}")
    print(f"Departments         : {df['Department'].nunique()}")
    print(f"Cities              : {df['City'].nunique()}")

    print("============================================")

    logger.info("Data Validation Report Generated.")