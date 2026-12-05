"""Command-line entry point for translation requests."""

import argparse

from .config import LANGUAGES
from .translator import translate


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Translate text between supported languages."
    )
    parser.add_argument("--source", required=True, choices=LANGUAGES)
    parser.add_argument("--target", required=True, choices=LANGUAGES)
    parser.add_argument("--text", required=True, help="Text to translate")
    args = parser.parse_args()

    try:
        print(translate(args.text, args.source, args.target))
    except (RuntimeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
