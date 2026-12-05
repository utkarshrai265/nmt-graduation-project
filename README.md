# Neural Machine Translation Graduation Project

This project explores neural machine translation between English and German,
Spanish, French, and Marathi using eight separately trained Keras/TensorFlow
models. The repository provides language and training configuration along with
a command-line interface for translation requests.

## Project snapshot

- **Directions:** English ↔ German, Spanish, French, and Marathi
- **Models:** Eight independent translation models
- **Training data:** 20,000–50,000 cleaned Tatoeba sentence pairs per direction
- **Training duration:** 30 epochs; approximately 2.5 hours per run
- **Frameworks:** Keras and TensorFlow

The Tatoeba corpus and trained model weights are not included in this
repository. Inference requires trained model artifacts and a configured
inference backend.

## Quick start

Requires Python 3.10 or later.

```bash
python -m pip install -e .
nmt-translate --source en --target fr --text "Hello, world!"
```

The command validates the requested language direction. It reports an error
when no inference backend is configured.

Install the ML framework dependencies with:

```bash
python -m pip install -e ".[ml]"
```

## Development

Run the test suite with:

```bash
python -m unittest discover -s tests
```

## Layout

```text
src/nmt_project/
  config.py       Project languages and training metadata
  translator.py   Translation interface
  cli.py          Command-line entry point
tests/
  test_translator.py
```
