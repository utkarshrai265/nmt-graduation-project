"""Project languages and baseline training metadata."""

LANGUAGES = {
    "en": "English",
    "de": "German",
    "es": "Spanish",
    "fr": "French",
    "mr": "Marathi",
}

TRANSLATION_DIRECTIONS = tuple(
    (source, target)
    for language in LANGUAGES
    if language != "en"
    for source, target in (("en", language), (language, "en"))
)

TRAINING = {
    "frameworks": ("Keras", "TensorFlow"),
    "models": len(TRANSLATION_DIRECTIONS),
    "sentence_pairs_per_direction": (20_000, 50_000),
    "epochs": 30,
    "estimated_hours_per_run": 2.5,
    "dataset": "Tatoeba",
}
