"""Train baseline supervised text classification models."""

from pathlib import Path
import sys

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from src.config import BASELINE_MODEL_PATH, DATA_PATH, MODEL_DIR, RANDOM_STATE, TEST_SIZE
from src.data import load_dataset


def build_baseline_models():
    return {
        "logreg": Pipeline(
            [
                ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
                ("clf", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
            ]
        ),
        "linear_svm": Pipeline(
            [
                ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
                ("clf", LinearSVC(random_state=RANDOM_STATE)),
            ]
        ),
        "nb": Pipeline(
            [
                ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
                ("clf", MultinomialNB()),
            ]
        ),
    }


def main():
    df = load_dataset(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        df["text"],
        df["label"],
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=df["label"],
    )

    models = build_baseline_models()
    scores = {}

    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        macro_f1 = f1_score(y_test, pred, average="macro")
        scores[name] = (macro_f1, model)
        print(f"\n[{name}] macro-F1: {macro_f1:.4f}")
        print(classification_report(y_test, pred))

    best_name = max(scores, key=lambda k: scores[k][0])
    best_model = scores[best_name][1]

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_model, BASELINE_MODEL_PATH)

    print(f"Best baseline model: {best_name}")
    print(f"Saved to: {BASELINE_MODEL_PATH}")


if __name__ == "__main__":
    main()
