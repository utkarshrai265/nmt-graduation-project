import unittest

from nmt_project.config import TRANSLATION_DIRECTIONS, TRAINING
from nmt_project.translator import translate


class TranslatorTests(unittest.TestCase):
    def test_project_has_eight_directions_and_models(self):
        self.assertEqual(len(TRANSLATION_DIRECTIONS), 8)
        self.assertEqual(TRAINING["models"], 8)

    def test_translation_requires_inference_backend(self):
        with self.assertRaisesRegex(RuntimeError, "No inference backend"):
            translate("Hello", "en", "fr")

    def test_rejects_unsupported_direction(self):
        with self.assertRaisesRegex(ValueError, "Unsupported translation direction"):
            translate("Hello", "de", "fr")

    def test_rejects_blank_text(self):
        with self.assertRaisesRegex(ValueError, "must not be empty"):
            translate("  ", "en", "fr")


if __name__ == "__main__":
    unittest.main()
