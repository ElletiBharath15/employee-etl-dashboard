from src.logger import logger
import sqlite3


def load_data(df):
    """
    Loads the cleaned data into a SQLite database.
    """

    try:
        # Connect to database
        connection = sqlite3.connect("database/employees.db")

        # Store data into a table named employees
        df.to_sql(
            "employees",
            connection,
            if_exists="replace",
            index=False
        )

        connection.close()
        logger.info("Data loaded into SQLite successfully.")
        print("✅ Data loaded successfully into SQLite database!")


    except Exception as e:
        logger.error(f"Database Error: {e}")
        print(f"❌ Error while loading data: {e}")