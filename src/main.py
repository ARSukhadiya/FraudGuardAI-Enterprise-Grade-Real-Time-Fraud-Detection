
from pipeline import FraudDetectionPipeline
import argparse

def main():
    """
    Main function to run the fraud detection pipeline with CLI support.
    """
    parser = argparse.ArgumentParser(description="Run the AI-Powered Fraud Detection Pipeline.")
    parser.add_argument('--data', type=str, default='data/simulated_transactions.csv', help='Path to the CSV data file.')
    parser.add_argument('--stream', action='store_true', help='Enable streaming (real-time batch) mode.')
    parser.add_argument('--batch_size', type=int, default=100, help='Batch size for streaming mode.')
    args = parser.parse_args()

    pipeline = FraudDetectionPipeline(data_path=args.data)
    pipeline.run(stream=args.stream, batch_size=args.batch_size)

if __name__ == "__main__":
    main()
