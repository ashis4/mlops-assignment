import argparse
import pandas as pd
import numpy as np
import yaml
import json
import logging
import time
import sys


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)
    return parser.parse_args()


def load_config(path):
    try:
        with open(path, "r") as f:
            config = yaml.safe_load(f)

        for key in ["seed", "window", "version"]:
            if key not in config:
                raise ValueError(f"Missing config key: {key}")

        return config

    except Exception as e:
        raise Exception(f"Config error: {str(e)}")


def load_data(path):
    try:
        df = pd.read_csv(path)

        if df.empty:
            raise ValueError("Empty CSV file")

        if "close" not in df.columns:
            raise ValueError("Missing 'close' column")

        return df

    except FileNotFoundError:
        raise Exception("Input file not found")

    except Exception as e:
        raise Exception(f"CSV error: {str(e)}")


def main():
    args = parse_args()

    logging.basicConfig(
        filename=args.log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    start_time = time.time()

    try:
        logging.info("Job started")

        # Load config
        config = load_config(args.config)
        np.random.seed(config["seed"])
        logging.info(f"Config loaded: {config}")

        # Load data
        df = load_data(args.input)
        logging.info(f"Rows loaded: {len(df)}")

        # Rolling mean
        df["rolling_mean"] = df["close"].rolling(window=config["window"]).mean()
        logging.info("Rolling mean calculated")

        # Signal
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
        logging.info("Signal generated")

        # Metrics
        signal_rate = df["signal"].mean()
        rows = len(df)
        latency = int((time.time() - start_time) * 1000)

        metrics = {
            "version": config["version"],
            "rows_processed": rows,
            "metric": "signal_rate",
            "value": float(signal_rate),
            "latency_ms": latency,
            "seed": config["seed"],
            "status": "success"
        }

        # Write metrics
        with open(args.output, "w") as f:
            json.dump(metrics, f)

        print(json.dumps(metrics))
        logging.info(f"Metrics: {metrics}")
        logging.info("Job completed successfully")

        sys.exit(0)

    except Exception as e:
        latency = int((time.time() - start_time) * 1000)

        error_output = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        with open(args.output, "w") as f:
            json.dump(error_output, f)

        logging.error(f"Error occurred: {str(e)}")
        print(json.dumps(error_output))

        sys.exit(1)


if __name__ == "__main__":
    main()