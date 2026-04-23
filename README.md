# MLOps Batch Job Assignment

## 📌 Overview

This project implements a batch processing pipeline that:

* Reads input data from a CSV file
* Applies rolling mean logic on the `close` column
* Generates trading signals based on comparison with rolling mean
* Outputs metrics in JSON format
* Logs execution details for observability

---

## ⚙️ Features

* CLI-based execution using argparse
* Config-driven pipeline using YAML
* Error handling (missing files, invalid data, etc.)
* Logging using Python logging module
* Reproducible results using seed
* Dockerized for portability and deployment

---

## 📂 Project Structure

mlops-assignment/
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── metrics.json
├── run.log
├── README.md

---

## ▶️ Run Locally

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## 🐳 Run with Docker

```bash
docker build -t mlops-assignment .
docker run --rm mlops-assignment
```

---

## 📊 Output Example

```json
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.0,
  "latency_ms": 50,
  "seed": 42,
  "status": "success"
}
```

---

## 🧠 Key Concepts

* Rolling Mean Calculation
* Signal Generation
* Batch Processing Pipeline
* Reproducibility using seed
* Observability using logging
* Containerization using Docker

---

## 👤 Author

Ashish Gaikar
