import pandas as pd
import numpy as np

def generate_data(size: int) -> pd.DataFrame:
    np.random.seed(42)
    data = {
        'Order ID': np.random.randint(1, 1000, size),
        'Customer ID': np.random.randint(1, 100, size),
        'Product Category': np.random.choice(['Electronics', 'Fashion', 'Home Goods'], size),
        'Order Date': pd.date_range(start='2022-01-01', periods=size),
        'Revenue': np.random.uniform(10, 100, size)
    }
    return pd.DataFrame(data)

if __name__ == '__main__':
    data = generate_data(1000)
    data.to_csv('data.csv', index=False)