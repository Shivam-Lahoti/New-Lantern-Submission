import json
from pathlib import Path

from app.schemas.request import PredictionRequest
from app.services.predictor import RelevantPriorPredictor


DATA_PATH = Path("data/relevant_priors_public.json")


def load_data() -> dict:
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def build_truth_map(data: dict) -> dict[tuple[str, str], bool]:
    return {
        (item["case_id"], item["study_id"]): item["is_relevant_to_current"]
        for item in data["truth"]
    }


def build_description_map(data: dict) -> dict[tuple[str, str], dict]:
    desc_map = {}

    for case in data["cases"]:
        case_id = case["case_id"]
        desc_map[(case_id, "CURRENT")] = case["current_study"]

        for prior in case["prior_studies"]:
            desc_map[(case_id, prior["study_id"])] = prior

    return desc_map


def evaluate() -> None:
    data = load_data()

    request_payload = PredictionRequest(
        challenge_id=data.get("challenge_id"),
        schema_version=data.get("schema_version"),
        cases=data["cases"],
    )

    truth_map = build_truth_map(data)
    desc_map = build_description_map(data)

    predictor = RelevantPriorPredictor()
    response = predictor.predict(request_payload)

    correct = 0
    incorrect = 0
    false_positives = []
    false_negatives = []

    for prediction in response.predictions:
        key = (prediction.case_id, prediction.study_id)
        actual = truth_map.get(key)
        predicted = prediction.predicted_is_relevant

        if actual is not None and predicted == actual:
            correct += 1
        else:
            incorrect += 1

            current = desc_map.get((prediction.case_id, "CURRENT"), {})
            prior = desc_map.get((prediction.case_id, prediction.study_id), {})

            error = {
                "case_id": prediction.case_id,
                "study_id": prediction.study_id,
                "predicted": predicted,
                "actual": actual,
                "current_desc": current.get("study_description"),
                "prior_desc": prior.get("study_description"),
                "current_date": current.get("study_date"),
                "prior_date": prior.get("study_date"),
            }

            if predicted is True and actual is False:
                false_positives.append(error)
            else:
                false_negatives.append(error)

    total = correct + incorrect
    accuracy = correct / total if total else 0.0

    print("=" * 60)
    print("Relevant Priors Public Evaluation")
    print("=" * 60)
    print(f"Total predictions: {total}")
    print(f"Correct:           {correct}")
    print(f"Incorrect:         {incorrect}")
    print(f"Accuracy:          {accuracy:.4f}")
    print()
    print(f"False positives:   {len(false_positives)}")
    print(f"False negatives:   {len(false_negatives)}")
    print("=" * 60)

    print("\nSample false positives:")
    for item in false_positives[:15]:
        print("\n", item)

    print("\nSample false negatives:")
    for item in false_negatives[:15]:
        print("\n", item)


if __name__ == "__main__":
    evaluate()