# Week-by-Week Execution Plan (Medical Spelling + Sentiment Analysis)

## Week 1: Scope, Roles, and Research Boundaries

- Confirm final project focus:
  - Task 1: Medical science spelling correction.
  - Task 2: Sentiment analysis prediction.
- Assign ownership for Task 1, Task 2, report drafting, deployment, and QA.
- Define coding standards, Git workflow, and document templates.
- Set internal deadlines before official submission deadline.

Output:
- Approved scope statement and role matrix.

## Week 2: Dataset Acquisition and Literature Review

- Task 1: obtain a medical corpus with at least 100,000 words.
- Task 2: select a labeled sentiment dataset from a secondary source.
- Collect references on MED, bigram language modeling, and sentiment classification.
- Draft problem statements and method justifications.

Output:
- Medical corpus + sentiment dataset + structured references list.

## Week 3: EDA and Preprocessing Pipelines

- Task 1: clean and tokenize medical corpus, build vocabulary and frequencies.
- Task 2: perform EDA on sentiment dataset:
  - class distribution
  - text length distribution
  - missing/noisy text analysis
- Implement reproducible preprocessing scripts.

Output:
- EDA visuals/tables and finalized preprocessing decisions.

## Week 4: Task 1 Core Spelling Engine

- Implement minimum edit distance candidate generation.
- Build unigram and bigram language model from medical corpus.
- Implement non-word detection and contextual real-word detection.
- Define error test suite using medical sentence examples.

Output:
- Working core engine with measurable correction behavior.

## Week 5: Task 1 GUI and Validation

- Complete required GUI features:
  - text editor (500 chars)
  - dictionary browse/search
  - highlight misspellings
  - click misspelled token for sorted suggestions with edit distance
- Run scenario-based tests and collect screenshots.

Output:
- Completed medical spelling correction GUI with test evidence.

## Week 6: Task 2 Baseline Sentiment Models

- Build at least n baseline supervised models (n = group members).
- Suggested baselines:
  - Logistic Regression
  - Linear SVM
  - Multinomial Naive Bayes
- Evaluate with accuracy, precision, recall, and macro-F1.

Output:
- Baseline performance comparison table.

## Week 7: Hyperparameter Tuning and Deployment

- Tune shortlisted sentiment models with GridSearchCV or RandomizedSearchCV.
- Select best model based on robust validation metrics.
- Deploy best sentiment model as standalone webpage.
- Verify end-to-end prediction and collect report screenshots.

Output:
- Tuned best model and live sentiment predictor webpage.

## Week 8: Final Report and Individual Demo Readiness

- Complete final report with mark-aligned sections and critical analysis.
- Finalize appendices (test logs, confusion matrix, contribution matrix).
- Rehearse individual 10-15 minute demo covering both systems.
- Final packaging and integrity checks.

Output:
- Final report, code package, datasets, and demo recording.
