"""Hyperparameter tuning using GridSearchCV."""

from pathlib import Path
import sys

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from src.config import BEST_MODEL_PATH, DATA_PATH, MODEL_DIR, RANDOM_STATE, TEST_SIZE
from src.data import load_dataset


def main():
    df = load_dataset(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        df["text"],
        df["label"],
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=df["label"],
    )

    pipeline = Pipeline(
        [
            ("tfidf", TfidfVectorizer()),
            ("clf", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
        ]
    )

    param_grid = {
        "tfidf__ngram_range": [(1, 1), (1, 2)],
        "tfidf__min_df": [1, 2],
        "clf__C": [0.1, 1.0, 5.0],
    }

    search = GridSearchCV(
        estimator=pipeline,
        param_grid=param_grid,
        scoring="f1_macro",
        cv=3,
        n_jobs=-1,
        verbose=1,
    )
    search.fit(X_train, y_train)

    print("Best params:", search.best_params_)
    print("Best CV score:", search.best_score_)

    pred = search.best_estimator_.predict(X_test)
    print("\nTest classification report:")
    print(classification_report(y_test, pred))

    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(search.best_estimator_, BEST_MODEL_PATH)
    print(f"Saved tuned model to: {BEST_MODEL_PATH}")


if __name__ == "__main__":
    main()
