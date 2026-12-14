import unittest

from organize import category_for, is_hidden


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
if __name__ == "__main__":
    unittest.main()
