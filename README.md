# Relevant Priors API

## Overview
This project predicts whether prior medical imaging studies are relevant to a current study for a patient.

## Approach

### 1. Text Normalization
- Lowercasing and cleaning
- Abbreviation expansion (e.g., CNTRST → contrast)

### 2. Feature Extraction
- Modality (MRI, CT, XR, Ultrasound)
- Anatomy groups (brain, chest, abdomen, breast, etc.)
- Intent keywords (stroke, trauma, screening, etc.)

### 3. Scoring Logic
- Jaccard similarity between descriptions
- Modality match bonus / mismatch penalty
- Anatomy overlap (strong signal)
- Intent similarity
- Contrast consistency
- Recency boost

### 4. Heuristics
- Hard reject if anatomy mismatch
- Breast studies handled with flexible rules
- Cross-modality allowed if anatomy matches
- Recent studies prioritized

## Results
- Accuracy: ~88.5%
- Total predictions: 27,614

## Tradeoffs
- Prioritized generalization over overfitting
- Rule-based system for interpretability
- Balanced precision vs recall

## Future Improvements
- Train ML model (logistic regression / gradient boosting)
- Use embeddings for semantic similarity
- Improve anatomical mapping
- Learn weights automatically

## Running Locally

### Install
pip install -r requirements.txt

### Start API
uvicorn app.main:app --reload

### Evaluate
python -m experiments.eval

## API

POST /predict

Input:
{
  "cases": [...]
}

Output:
{
  "predictions": [...]
}

## Deployment
Deploy using Render or similar service:
uvicorn app.main:app --host 0.0.0.0 --port 10000

## Summary
This solution combines structured heuristics with similarity scoring to provide a fast, interpretable, and reasonably accurate system for identifying relevant prior studies.
