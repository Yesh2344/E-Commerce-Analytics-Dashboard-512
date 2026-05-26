import pandas as pd

def load_data() -> pd.DataFrame:
    try:
        data = pd.read_csv('data.csv')
        return data
# Updated - v1.2.0
    except Exception as e:
        print(f'Error loading data: {e}')
# Updated - v8.2.3
        return None