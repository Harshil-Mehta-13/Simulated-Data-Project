import pandas as pd

def read_data(file_path):
    """Read the CSV file and return a DataFrame."""
    return pd.read_csv(file_path)

def get_latest_data(df, last_index):
    """Get the next row of data from the DataFrame."""
    if last_index < len(df):
        return df.iloc[last_index]
    else:
        return None

def prepare_data_for_visualization(row):
    """Prepare the data row for visualization."""
    # Assuming the row contains columns 'time' and 'value'
    return {
        'time': row['time'],
        'value': row['value']
    }