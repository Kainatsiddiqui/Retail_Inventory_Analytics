import pyodbc


def get_connection():

    conn = pyodbc.connect(
        "Driver={SQL Server};"
        "Server=localhost\\SQLEXPRESS;"
        "Database=RetailInventoryAnalytics;"
        "Trusted_Connection=yes;"
    )

    print("Connected Successfully!")

    return conn