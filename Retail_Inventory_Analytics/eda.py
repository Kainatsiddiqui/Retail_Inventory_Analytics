
# ================== Basic Information ==================

def dataset_overview(df):
    """
    Display basic information about the dataset. 
    Includes shape, data types and first five records.
    """
    print("="*50)
    print("Dataset Shape")
    print("="*50)
    print(df.shape)

    print()

    print("="*50)
    print("Dataset Information")
    print("="*50)
    df.info()

    print()

    print("="*50)
    print("First Five Records")
    print("="*50)
    print(df.head())

def missing_value_analysis(df):
    """
    Display columns with missing values and total missing values.
    """

    print("=" * 50)
    print("Missing Value Analysis")
    print("=" * 50)

    missing = df.isnull().sum()
    total_missing = 0

    for column, count in missing.items():
        if count > 0:
            total_missing += count
            print(f"{column:<25} {count}")

    print("-" * 50)
    print(f"Total Missing Values: {total_missing}")

def duplicate_analysis(df):
    """
    Display duplicate row statistics.
    """

    print("=" * 50)
    print("Duplicate Analysis")
    print("=" * 50)

    total_rows = len(df)
    duplicate_rows = df.duplicated().sum()

    duplicate_percent = (duplicate_rows / total_rows) * 100

    print(f"Total Duplicate Rows : {duplicate_rows}")
    print(f"Duplicate Percentage : {duplicate_percent:.2f}%")

def summary_statistics(df):
    """
    Display summary statistics for numerical and categorical columns.
    """

    print("="*50)
    print("Numerical Summary")
    print("="*50)
    print(df.describe())

    print()

    print("="*50)
    print("Categorical Summary")
    print("="*50)
    print(df.describe(include="object"))
