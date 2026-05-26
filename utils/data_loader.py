import pandas as pd

def load_data() -> pd.DataFrame:
    try:
        data = pd.read_csv('data.csv')
        return data
    except Exception as e:
        print(f'Error loading data: {e}')
        return None