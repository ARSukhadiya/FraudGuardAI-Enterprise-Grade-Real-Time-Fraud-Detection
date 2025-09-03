import pandas as pd
import logging
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler
import shap
import matplotlib.pyplot as plt
from streaming import DataStreamer


class FraudDetectionPipeline:
    """
    End-to-end machine learning pipeline for fraud detection.
    Args:
        data_path (str): Path to the CSV data file.
    """

    def __init__(self, data_path):
        """
        Initialize the pipeline with the data path.
        """
        self.data_path = data_path
        self.model = None
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    def load_data(self):
        """
        Load data from a CSV file.
        Returns:
            pd.DataFrame: Loaded data.
        """
        logging.info("Loading data...")
        return pd.read_csv(self.data_path)

    def preprocess_data(self, data):
        """
        Preprocess the data: handle missing values and scale features.
        Args:
            data (pd.DataFrame): Raw data.
        Returns:
            tuple: Split and scaled data (X_train, X_test, y_train, y_test).
        """
        logging.info("Preprocessing data...")
        # Fill missing values
        data = data.fillna(data.median(numeric_only=True))
        X = data.drop('is_fraud', axis=1)
        y = data['is_fraud']
        # Feature scaling
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        return train_test_split(X_scaled, y, test_size=0.2, random_state=42)

    def train_model(self, X_train, y_train):
        """
        Train the fraud detection model.
        Args:
            X_train (pd.DataFrame): Training features.
            y_train (pd.Series): Training labels.
        """
        logging.info("Training model...")
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.model.fit(X_train, y_train)

    def evaluate_model(self, X_test, y_test):
        """
        Evaluate the trained model.
        Args:
            X_test (pd.DataFrame): Test features.
            y_test (pd.Series): Test labels.
        """
        logging.info("Evaluating model...")
        predictions = self.model.predict(X_test)
        logging.info(f"Model Accuracy: {accuracy_score(y_test, predictions)}")
        logging.info("Classification Report:\n" + classification_report(y_test, predictions))

    def explain_model(self, X_train):
        """
        Generate and plot SHAP feature importance for the trained model.
        Args:
            X_train (np.ndarray): Training features (scaled).
        """
        logging.info("Generating SHAP feature importance plot...")
        explainer = shap.TreeExplainer(self.model)
        shap_values = explainer.shap_values(X_train)
        plt.figure()
        shap.summary_plot(shap_values, X_train, show=False)
        plt.title("SHAP Feature Importance")
        plt.savefig("shap_feature_importance.png")
        plt.close()

    def run(self, stream=False, batch_size=100):
        """
        Run the entire pipeline, including model explainability and optional streaming.
        Args:
            stream (bool): If True, process data in batches as a stream.
            batch_size (int): Batch size for streaming.
        """
        if stream:
            logging.info("Running pipeline in streaming mode...")
            streamer = DataStreamer(self.data_path, batch_size=batch_size)
            for batch in streamer.stream():
                if 'is_fraud' not in batch.columns:
                    continue
                X = batch.drop('is_fraud', axis=1)
                y = batch['is_fraud']
                scaler = StandardScaler()
                X_scaled = scaler.fit_transform(X)
                X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)
                self.train_model(X_train, y_train)
                acc = accuracy_score(y_test, self.model.predict(X_test))
                logging.info(f"Batch accuracy: {acc}")
        else:
            data = self.load_data()
            X_train, X_test, y_train, y_test = self.preprocess_data(data)
            self.train_model(X_train, y_train)
            self.evaluate_model(X_test, y_test)
            self.explain_model(X_train)
