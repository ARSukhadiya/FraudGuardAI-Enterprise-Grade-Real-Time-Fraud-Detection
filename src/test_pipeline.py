import unittest
import pandas as pd
from src.pipeline import FraudDetectionPipeline

class TestFraudDetectionPipeline(unittest.TestCase):
    def setUp(self):
        # Create a small sample dataframe for testing
        self.data = pd.DataFrame({
            'feature1': [1, 2, 3, 4],
            'feature2': [10, 20, 30, 40],
            'is_fraud': [0, 1, 0, 1]
        })
        self.pipeline = FraudDetectionPipeline(data_path=None)

    def test_preprocess_data(self):
        X_train, X_test, y_train, y_test = self.pipeline.preprocess_data(self.data)
        self.assertEqual(X_train.shape[1], 2)
        self.assertEqual(len(y_train) + len(y_test), 4)

    def test_train_and_evaluate(self):
        X_train, X_test, y_train, y_test = self.pipeline.preprocess_data(self.data)
        self.pipeline.train_model(X_train, y_train)
        self.assertIsNotNone(self.pipeline.model)
        # Evaluate should not raise
        self.pipeline.evaluate_model(X_test, y_test)

if __name__ == "__main__":
    unittest.main()
