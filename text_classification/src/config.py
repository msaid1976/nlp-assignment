from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "sentiment_dataset_sample.csv"
MODEL_DIR = BASE_DIR / "models"
BASELINE_MODEL_PATH = MODEL_DIR / "baseline_model.joblib"
BEST_MODEL_PATH = MODEL_DIR / "best_model.joblib"
RANDOM_STATE = 42
TEST_SIZE = 0.2
