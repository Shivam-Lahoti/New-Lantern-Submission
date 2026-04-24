import re


ABBREVIATIONS = {
    "w/o": "without",
    "wo": "without",
    "w/": "with",
    "cntrst": "contrast",
    "cntst": "contrast",
    "contrst": "contrast",
    "cont": "contrast",
    "abd": "abdomen",
    "pelv": "pelvis",
    "bilat": "bilateral",
    "bi": "bilateral",
    "lt": "left",
    "rt": "right",
    "pa": "posterior anterior",
    "lat": "lateral",
    "2v": "2 view",
    "mammo": "mammography",
    "mam": "mammography",
    "c-spine": "cervical spine",
    "t-spine": "thoracic spine",
    "l-spine": "lumbar spine",
}


def normalize_text(text: str | None) -> str:
    if not text:
        return ""

    text = text.lower().strip()

    for old, new in ABBREVIATIONS.items():
        text = text.replace(old, new)

    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def tokenize(text: str | None) -> set[str]:
    return set(normalize_text(text).split())