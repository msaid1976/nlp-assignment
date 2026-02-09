# NLP Assignment Starter Repository (Medical + Sentiment)

This repository is structured for the CT052-3-M-NLP assignment and includes:

- A complete week-by-week execution plan.
- A report template aligned exactly to assignment marking criteria.
- Starter architecture for:
  - Task 1: Medical-domain spelling correction system (non-word + real-word/context errors).
  - Task 2: Supervised sentiment analysis model, tuning, and deployment.

## Repository Structure

```text
.
|-- docs/
|   |-- 01_weekly_execution_plan.md
|   `-- 02_report_template.md
|-- scripts/
|   |-- setup_env.ps1
|   |-- run_spelling_app.ps1
|   |-- run_sentiment_train.ps1
|   `-- run_sentiment_web.ps1
|-- spelling_system/
|   |-- app.py
|   |-- data/
|   |   `-- corpus_sample.txt
|   `-- src/
|       |-- __init__.py
|       |-- edit_distance.py
|       |-- language_model.py
|       |-- preprocess.py
|       `-- spell_corrector.py
|-- text_classification/
|   |-- data/
|   |   `-- sentiment_dataset_sample.csv
|   |-- deployment/
|   |   |-- app.py
|   |   `-- templates/
|   |       `-- index.html
|   |-- models/
|   `-- src/
|       |-- __init__.py
|       |-- config.py
|       |-- data.py
|       |-- evaluate.py
|       |-- train.py
|       `-- tune.py
|-- .gitignore
|-- requirements.txt
`-- README.md
```

## Quick Start (One Shared Virtual Environment)

1. Create virtual environment and install all dependencies used by both apps.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Or run the helper setup script.

```powershell
.\scripts\setup_env.ps1
```

3. Run medical spelling GUI app.

```powershell
python spelling_system/app.py
```

4. Train sentiment models.

```powershell
python text_classification/src/train.py
python text_classification/src/tune.py
```

5. Run deployed sentiment web app.

```powershell
python text_classification/deployment/app.py
```

## Notes

- Replace sample corpora/datasets with your real assignment datasets.
- Task 1 must use a medical science corpus with at least 100,000 words.
- Task 2 in this project is configured for sentiment prediction using traditional supervised ML (not deep learning).
