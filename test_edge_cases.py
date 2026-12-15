import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from organize import organize_folder


class TestEdgeCases(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_dry_run_lists_each_planned_move(self):
        (self.folder / "photo.jpg").write_text("x")
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            organize_folder(self.folder, dry_run=True)
        output = buffer.getvalue()
        self.assertIn("photo.jpg", output)
        self.assertIn("Images", output)

    def test_missing_folder_raises_clear_error(self):
        missing = self.folder / "nope"
        with self.assertRaises(ValueError):
            organize_folder(missing)

    def test_file_without_extension_goes_to_other(self):
        (self.folder / "README").write_text("x")
        organize_folder(self.folder)
        self.assertTrue((self.folder / "Other" / "README").exists())

    def test_running_twice_does_nothing_the_second_time(self):
        (self.folder / "photo.jpg").write_text("x")
        organize_folder(self.folder)
        second = organize_folder(self.folder)
        self.assertEqual(second, {})
        self.assertTrue((self.folder / "Images" / "photo.jpg").exists())

    def test_names_that_differ_only_in_case_both_survive(self):
        (self.folder / "photo.JPG").write_text("upper")
        (self.folder / "photo.jpg").write_text("lower")
        organize_folder(self.folder)
        self.assertEqual(len(list((self.folder / "Images").iterdir())), 2)

    def test_double_extension_goes_to_archives(self):
        (self.folder / "archive.tar.gz").write_text("x")
        organize_folder(self.folder)
        self.assertTrue((self.folder / "Archives" / "archive.tar.gz").exists())


if __name__ == "__main__":
    unittest.main()
