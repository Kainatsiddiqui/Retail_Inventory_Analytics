import pyodbc
import pandas as pd
import database

def load_data(conn):
    conn = database.get_connection()
    query = """
        SELECT *
        FROM retail_store_inventory;
        """

    df = pd.read_sql(query, conn)

    return df
