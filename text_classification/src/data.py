"""Dataset helpers for text classification experiments."""

import pandas as pd


REQUIRED_COLUMNS = {"text", "label"}


def load_dataset(path):
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing columns: {sorted(missing)}")

    df = df[["text", "label"]].dropna()
    df["text"] = df["text"].astype(str)
    df["label"] = df["label"].astype(str)
    return df
