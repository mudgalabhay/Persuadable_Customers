import pandas as pd
import numpy as np

from pathlib import Path


def generate(n=20000, seed=42):
    rng = np.random.default_rng(seed)
    ids = np.arange(1, n + 1)
    customers = pd.DataFrame({
        "customer_id": ids,
        "age": rng.integers(18, 75, n),
        "tenure_months": rng.integers(1, 120, n),
        "region": rng.choice(["north", "south", "east", "west"], n),
    })
    counts = rng.poisson(rng.gamma(2, 2, n))
    days_ago = rng.integers(1, 181, counts.sum())
    transactions = pd.DataFrame({
        "customer_id": np.repeat(ids, counts),
        "transaction_date": pd.Timestamp("2026-10-01") - pd.to_timedelta(days_ago, "D"),
        "amount": rng.gamma(2, 30, counts.sum()).round(2) + 1,
    })


if __name__ == "__main__":
    data_dir = Path(__file__).parent.parent / "data"
    data_dir.mkdir(exist_ok=True)

    for name, df in zip(["customers", "transactions", "campaign"], generate()):
        df.to_csv(f"data/01_raw/{name}.csv", index=False)
        print(name, len(df))