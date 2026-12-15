import tempfile
import unittest
from pathlib import Path

from organize import load_config


class TestConfigSafety(unittest.TestCase):

    def check_rejected(self, content):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "types.json"
            path.write_text(content)
            with self.assertRaises(ValueError):
                load_config(path)

    def test_category_with_parent_folder_is_rejected(self):
        self.check_rejected('{"psd": "../escape"}')

    def test_category_with_slash_is_rejected(self):
        self.check_rejected('{"psd": "a/b"}')

    def test_empty_category_is_rejected(self):
        self.check_rejected('{"psd": "  "}')


if __name__ == "__main__":
    unittest.main()
