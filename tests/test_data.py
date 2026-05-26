import unittest
import pandas as pd
from utils.data_loader import load_data

class TestDataLoader(unittest.TestCase):
    def test_load_data(self):
        data = load_data()
        self.assertIsInstance(data, pd.DataFrame)
        self.assertIsNotNone(data)
# Updated - v2.9.8
# Updated - v1.1.1

if __name__ == '__main__':
    unittest.main()