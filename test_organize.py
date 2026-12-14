import tempfile
import unittest
from pathlib import Path

from organize import category_for, is_hidden, unique_path

class TestCategoryFor(unittest.TestCase):

    def test_image_extension(self):
        self.assertEqual(category_for("photo.jpg"), "Images")

    def test_uppercase_extension(self):
        self.assertEqual(category_for("PHOTO.JPG"), "Images")

    def test_document_extension(self):
        self.assertEqual(category_for("report.pdf"), "Documents")

    def test_unknown_extension_goes_to_other(self):
        self.assertEqual(category_for("data.xyz"), "Other")

    def test_no_extension_goes_to_other(self):
        self.assertEqual(category_for("Makefile"), "Other")

    def test_double_extension_uses_last_part(self):
        self.assertEqual(category_for("backup.tar.gz"), "Archives")

class TestIsHidden(unittest.TestCase):

    def test_dotfile_is_hidden(self):
        self.assertTrue(is_hidden(".bashrc"))

    def test_normal_file_is_not_hidden(self):
        self.assertFalse(is_hidden("report.pdf"))

    def test_dot_in_middle_is_not_hidden(self):
        self.assertFalse(is_hidden("my.file.txt"))
class TestUniquePath(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_unused_name_is_returned_unchanged(self):
        target = self.folder / "report.pdf"
        self.assertEqual(unique_path(target), target)

    def test_existing_name_gets_suffix_1(self):
        (self.folder / "report.pdf").touch()
        result = unique_path(self.folder / "report.pdf")
        self.assertEqual(result, self.folder / "report_1.pdf")

    def test_suffix_keeps_counting(self):
        (self.folder / "report.pdf").touch()
        (self.folder / "report_1.pdf").touch()
        result = unique_path(self.folder / "report.pdf")
        self.assertEqual(result, self.folder / "report_2.pdf")

    def test_file_without_extension(self):
        (self.folder / "Makefile").touch()
        result = unique_path(self.folder / "Makefile")
        self.assertEqual(result, self.folder / "Makefile_1")

if __name__ == "__main__":
    unittest.main()
