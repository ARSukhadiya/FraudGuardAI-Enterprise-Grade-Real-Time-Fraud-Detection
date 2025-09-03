import pandas as pd
import time
import logging

class DataStreamer:
    """
    Simulate real-time data ingestion by streaming batches from a CSV file.
    """
    def __init__(self, data_path, batch_size=100):
        self.data_path = data_path
        self.batch_size = batch_size
        self.data_iter = pd.read_csv(data_path, chunksize=batch_size)

    def stream(self):
        """
        Yield batches of data, simulating real-time ingestion.
        """
        for batch in self.data_iter:
            logging.info(f"Streaming batch of size {len(batch)}")
            yield batch
            time.sleep(1)  # Simulate delay for real-time effect
