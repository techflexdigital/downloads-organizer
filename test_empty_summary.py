import contextlib
import io
import tempfile
import unittest

from organize import main


class TestEmptyFolderSummary(unittest.TestCase):

    def test_empty_folder_prints_zero_file_summary(self):
        buffer = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp:
            with contextlib.redirect_stdout(buffer):
                main([tmp])
        self.assertIn("0 file(s)", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
