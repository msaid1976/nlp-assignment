"""Evaluate saved model on holdout split for reporting."""

from pathlib import Path
import sys

import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from src.config import BASELINE_MODEL_PATH, BEST_MODEL_PATH, DATA_PATH, RANDOM_STATE, TEST_SIZE
from src.data import load_dataset


def load_best_available_model():
    if BEST_MODEL_PATH.exists():
        return BEST_MODEL_PATH
    if BASELINE_MODEL_PATH.exists():
        return BASELINE_MODEL_PATH
    raise FileNotFoundError("No trained model found. Run train.py or tune.py first.")


def main():
    df = load_dataset(DATA_PATH)
    _, X_test, _, y_test = train_test_split(
        df["text"],
        df["label"],
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=df["label"],
    )

    model_path = load_best_available_model()
    model = joblib.load(model_path)
    pred = model.predict(X_test)

    print(f"Model evaluated: {model_path}")
    print(f"Accuracy: {accuracy_score(y_test, pred):.4f}")
    print(f"Macro-F1: {f1_score(y_test, pred, average='macro'):.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, pred))
    print("Confusion Matrix:")
    print(confusion_matrix(y_test, pred))


if __name__ == "__main__":
    main()
