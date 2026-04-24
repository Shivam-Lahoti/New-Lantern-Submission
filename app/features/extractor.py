from app.features.text_normalizer import normalize_text, tokenize
from app.utils.constants import MODALITIES, ANATOMY_GROUPS, INTENT_KEYWORDS


def extract_modality(description: str | None) -> str | None:
    text = normalize_text(description)
    tokens = set(text.split())

    for modality, aliases in MODALITIES.items():
        if tokens.intersection(aliases):
            return modality

    return None


def extract_anatomy_groups(description: str | None) -> set[str]:
    text = normalize_text(description)
    tokens = set(text.split())

    groups = set()
    for group, keywords in ANATOMY_GROUPS.items():
        if tokens.intersection(keywords):
            groups.add(group)

    return groups


def extract_intent_keywords(description: str | None) -> set[str]:
    tokens = tokenize(description)
    return tokens.intersection(INTENT_KEYWORDS)


def has_contrast(description: str | None) -> bool | None:
    text = normalize_text(description)

    if "without contrast" in text or "no contrast" in text:
        return False

    if "with contrast" in text or "contrast" in text:
        return True

    return None