"""Translation interface."""

from .config import LANGUAGES, TRANSLATION_DIRECTIONS


def translate(text: str, source: str, target: str) -> str:
    """Validate a translation request and require an inference backend."""
    if source not in LANGUAGES:
        raise ValueError(f"Unsupported source language: {source}")
    if target not in LANGUAGES:
        raise ValueError(f"Unsupported target language: {target}")
    if (source, target) not in TRANSLATION_DIRECTIONS:
        raise ValueError(f"Unsupported translation direction: {source} -> {target}")
    if not text.strip():
        raise ValueError("Text to translate must not be empty.")

    raise RuntimeError(
        f"No inference backend is configured for {source} -> {target}."
    )
