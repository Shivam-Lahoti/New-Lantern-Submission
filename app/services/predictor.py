from datetime import datetime

from app.schemas.request import PredictionRequest
from app.schemas.response import Prediction, PredictionResponse
from app.features.similarity import relevance_score
from app.features.text_normalizer import normalize_text
from app.features.extractor import extract_modality, extract_anatomy_groups


class RelevantPriorPredictor:
    def __init__(self, threshold: float = 0.32):
        self.threshold = threshold

    def predict(self, payload: PredictionRequest) -> PredictionResponse:
        predictions: list[Prediction] = []

        for case in payload.cases:
            for prior in case.prior_studies:
                is_relevant = self._is_relevant(
                    case.current_study.study_description,
                    prior.study_description,
                    case.current_study.study_date,
                    prior.study_date,
                )

                predictions.append(
                    Prediction(
                        case_id=case.case_id,
                        study_id=prior.study_id,
                        predicted_is_relevant=is_relevant,
                    )
                )

        return PredictionResponse(predictions=predictions)

    def _is_relevant(
        self,
        current_description: str,
        prior_description: str,
        current_date: str | None,
        prior_date: str | None,
    ) -> bool:
        current_norm = normalize_text(current_description)
        prior_norm = normalize_text(prior_description)

        if not current_norm or not prior_norm:
            return False

        if current_norm == prior_norm:
            return True

        current_mod = extract_modality(current_description)
        prior_mod = extract_modality(prior_description)

        current_anatomy = extract_anatomy_groups(current_description)
        prior_anatomy = extract_anatomy_groups(prior_description)

        if current_anatomy and prior_anatomy:
            if not current_anatomy.intersection(prior_anatomy):
                return False

        if self._is_breast(current_norm) and self._is_breast(prior_norm):
            score = 0.3

            if current_mod != prior_mod:
                score += 0.1

            score += self._recency_boost(current_date, prior_date)

            return score > 0.25

        score = relevance_score(current_norm, prior_norm)

        if current_anatomy and prior_anatomy:
            if current_anatomy.intersection(prior_anatomy):
                score += 0.35

        if current_mod and prior_mod and current_mod != prior_mod:
            score -= 0.1

        score += self._recency_boost(current_date, prior_date)

        return score >= self.threshold

    def _is_breast(self, text: str) -> bool:
        return any(
            term in text
            for term in ["breast", "mammography", "mammogram", "mammo", "mam"]
        )

    def _recency_boost(self, current_date: str | None, prior_date: str | None) -> float:
        current = self._parse_date(current_date)
        prior = self._parse_date(prior_date)

        if not current or not prior:
            return 0.0

        diff_days = abs((current - prior).days)

        if diff_days <= 365:
            return 0.3
        elif diff_days <= 3 * 365:
            return 0.15
        elif diff_days > 10 * 365:
            return -0.05

        return 0.0

    def _parse_date(self, value: str | None) -> datetime | None:
        if not value:
            return None

        try:
            return datetime.strptime(value, "%Y-%m-%d")
        except Exception:
            return None