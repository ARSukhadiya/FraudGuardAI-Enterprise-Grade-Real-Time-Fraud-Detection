# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the code
COPY src/ ./src/
COPY data/ ./data/
COPY notebooks/ ./notebooks/
COPY docs/ ./docs/

# Default command to run the pipeline
CMD ["python", "src/main.py"]
