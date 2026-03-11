import pandas as pd

try:
    # Read data from CSV
    df = pd.read_csv('inser_values_subs.csv')

    print(df.head())
except Exception as e:
    print(f"Error: {e}")