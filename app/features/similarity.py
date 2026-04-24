from app.features.text_normalizer import tokenize
from app.features.extractor import (
    extract_modality,
    extract_anatomy_groups,
    extract_intent_keywords,
    has_contrast,
)


def jaccard_similarity(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0

    return len(a.intersection(b)) / len(a.union(b))


def relevance_score(current_description: str, prior_description: str) -> float:
    current_tokens = tokenize(current_description)
    prior_tokens = tokenize(prior_description)

    score = 0.0

    text_sim = jaccard_similarity(current_tokens, prior_tokens)
    score += text_sim * 0.35

    current_modality = extract_modality(current_description)
    prior_modality = extract_modality(prior_description)

    if current_modality and prior_modality:
        if current_modality == prior_modality:
            score += 0.30
        else:
            score -= 0.35

    current_anatomy = extract_anatomy_groups(current_description)
    prior_anatomy = extract_anatomy_groups(prior_description)

    if current_anatomy and prior_anatomy:
        overlap = current_anatomy.intersection(prior_anatomy)
        if overlap:
            score += 0.35
        else:
            score -= 0.35

    current_intent = extract_intent_keywords(current_description)
    prior_intent = extract_intent_keywords(prior_description)

    if current_intent and prior_intent:
        score += jaccard_similarity(current_intent, prior_intent) * 0.20

    current_contrast = has_contrast(current_description)
    prior_contrast = has_contrast(prior_description)

    if current_contrast is not None and prior_contrast is not None:
        if current_contrast == prior_contrast:
            score += 0.05

    return score