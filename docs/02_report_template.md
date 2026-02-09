# Report Template (Exact Mark-Aligned Headings)

## Cover Page

- Module: CT052-3-M-NLP Natural Language Processing
- Assignment: In-Course Assessment
- Group Members, IDs, Intake, Lecturer
- Submission Date

## Abstract

- Summary of both systems, methods, and key findings.

## Table of Contents

## List of Figures

## List of Tables

## PART A - REPORT (60 MARKS)

## 1. Task 1: Medical Spelling Correction System (30 Marks)

### 1.1 Introduction to Candidate Techniques (05 Marks)

- Problem definition in medical text context:
  - non-word errors
  - real-word/context errors
- Review of existing systems and candidate NLP techniques.
- Candidate libraries/packages explored.
- Justification of final selected methods.

### 1.2 Edit Distance (05 Marks)

- Minimum edit distance fundamentals.
- Variants (Levenshtein, Damerau-Levenshtein, weighted MED).
- Final variant selection rationale for medical vocabulary.

### 1.3 Formulation and Design (05 Marks)

- End-to-end architecture diagram.
- Medical corpus description (source, size, suitability, >=100,000 words).
- Detection pipeline using bigram + MED + additional NLP technique.
- GUI design mapped to all assignment requirements.

### 1.4 Implementation (10 Marks)

- Corpus preprocessing and vocabulary construction.
- Unigram/bigram modeling details.
- Candidate generation, ranking, and contextual scoring.
- GUI implementation details and engineering optimizations.

### 1.5 Results and Discussion (05 Marks)

- Screenshots of all required features.
- Test cases for non-word and real-word medical sentence errors.
- Strengths, limitations, error analysis, and improvements.

## 2. Task 2: Sentiment Analysis Model Building (30 Marks)

### 2.1 Dataset and Exploratory Data Analysis (EDA) (08 Marks)

- Sentiment prediction problem statement and business context.
- Dataset source, suitability, and literature review.
- Data preparation and cleaning workflow.
- EDA findings with figures and class balance analysis.
- Proposed n candidate supervised ML models.

### 2.2 Supervised Text Classification Model (12 Marks)

- Feature engineering (for example TF-IDF).
- Baseline model development and implementation details.
- Experimental setup and reproducibility.
- Baseline performance metrics and interpretation.

### 2.3 Hyperparameter Tuning and Evaluation (07 Marks)

- Tuning strategy (GridSearchCV or RandomizedSearchCV).
- Parameter search space and validation approach.
- Tuned performance and critical model comparison.
- Comparison with prior related sentiment studies.
- Final best-model justification.

### 2.4 Model Deployment (03 Marks)

- Deployment architecture (standalone webpage).
- Input/output prediction workflow.
- Practical usability and limitations.

## 3. Integrated Discussion

- Cross-task insights from medical spelling + sentiment analytics.
- Technical tradeoffs and practical constraints.
- Recommendations for future improvements.

## 4. Conclusion

- Final summary of contributions and outcomes.

## References

- Use required citation style consistently (APA/IEEE).

## Appendices

### Appendix A: Contribution Matrix

- Member-wise contribution table.

### Appendix B: Additional Results

- Extra figures, confusion matrices, and extended test cases.

### Appendix C: Reproducibility Guide

- Environment setup, commands, and runtime notes.

## PART B - INDIVIDUAL DEMONSTRATION CHECKLIST (40 MARKS)

### B.1 Spelling System Demo (20 Marks)

- Demonstrate all GUI requirements and correction logic.
- Reflect on strengths, limits, and future improvements.

### B.2 Sentiment Model Demo (20 Marks)

- Demonstrate deployed sentiment predictor with live input.
- Reflect on model building, tuning, and evaluation findings.

### B.3 Recording Constraints

- Duration: 10-15 minutes.
- Face and voice clearly shown.
