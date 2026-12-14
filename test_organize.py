import unittest

from organize import category_for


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


if __name__ == "__main__":
    unittest.main()
