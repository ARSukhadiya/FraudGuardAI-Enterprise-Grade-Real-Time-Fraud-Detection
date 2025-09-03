
# AI-Powered Fraud Detection Engine on IBM LinuxONE

## SFBU Capstone Project (In Progress)

**Objective:**
Build and train an AI model to identify fraudulent financial transaction patterns in large-scale datasets, leveraging IBM LinuxONE's enterprise-grade platform.
Build and train an AI model to identify fraudulent financial transaction patterns in large-scale datasets, leveraging IBM LinuxONE's enterprise-grade platform.

**Key Features:**
- Modular, maintainable Python codebase
- End-to-end ML pipeline with Scikit-learn
- Logging for transparency and debugging
- Real-time anomaly detection
- Secure deployment on IBM LinuxONE

**Actions:**
- Architect and deploy a robust ML pipeline
- Process and analyze simulated financial transaction data
- Train, validate, and evaluate fraud detection models
- Deploy within a secure z/OS container environment

**Learning/Outcome:**
Achieve high model accuracy (>98%) and validate security/scalability for enterprise AI workloads.

## Project Structure

```
.
├── data
│   └── simulated_transactions.csv
├── docs
│   └── architecture.png
├── notebooks
│   └── eda.ipynb
├── src
│   ├── __init__.py
│   ├── main.py
│   └── pipeline.py
├── requirements.txt
└── README.md
```

## Getting Started

1. **Clone the repository:**
    ```bash
    git clone <repository-url>
    ```
2. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3. **Run the pipeline:**
    ```bash
    python src/main.py
    ```

## Advanced Usage

- Customize data path or model parameters in `src/main.py` and `src/pipeline.py`.
- View logs for pipeline progress and results (INFO level by default).
- Extend preprocessing and feature engineering in `pipeline.py` for improved accuracy.

## Logging

This project uses Python's built-in `logging` module for status updates and debugging. Logs are printed to the console by default.

## Contributing

Pull requests and suggestions are welcome! Please ensure code quality and documentation for all contributions.
