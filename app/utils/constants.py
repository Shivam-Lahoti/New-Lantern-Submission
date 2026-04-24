MODALITIES = {
    "mri": {"mri", "mr"},
    "ct": {"ct", "cat"},
    "xray": {"xray", "x", "ray", "xr", "radiograph"},
    "ultrasound": {"ultrasound", "us"},
    "nuclear": {"nm", "nuclear", "spect", "pet", "v", "q"},
    "fluoro": {"fluoro", "fluoroscopy"},
    "mammogram": {"mammography", "mammogram", "mammo", "mam"},
}

ANATOMY_GROUPS = {
    "brain_head": {
        "brain", "head", "skull", "stroke", "intracranial", "sinus", "sinuses",
        "maxfacial", "facial"
    },
    "neck_carotid": {
        "neck", "carotid"
    },
    "chest_lung": {
        "chest", "lung", "pulmonary", "thorax", "rib", "ribs"
    },
    "abdomen_pelvis": {
        "abdomen", "abdominal", "pelvis", "pelvic", "liver", "kidney",
        "renal", "pancreas", "spleen", "bowel", "colon"
    },
    "spine": {
        "spine", "cervical", "thoracic", "lumbar", "sacrum"
    },
    "breast": {
        "breast", "mammography", "mammogram", "mammo", "mam"
    },
    "heart": {
        "cardiac", "heart", "coronary", "myo", "myocardial", "perfusion", "spect"
    },
    "vascular": {
        "vascular", "artery", "arterial", "venous", "vein", "doppler", "angiogram",
        "angio", "cta"
    },
    "upper_extremity": {
        "shoulder", "humerus", "elbow", "forearm", "wrist", "hand", "finger"
    },
    "lower_extremity": {
        "leg", "legs", "le", "hip", "femur", "knee", "tibia", "fibula",
        "ankle", "foot"
    },
    "thyroid": {
        "thyroid"
    },
}

INTENT_KEYWORDS = {
    "stroke", "trauma", "cancer", "mass", "tumor", "follow", "screening",
    "pain", "fracture", "infection", "metastasis", "aneurysm", "bleed",
    "hemorrhage", "embolism", "biopsy", "diagnostic"
}