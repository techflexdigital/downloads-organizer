import tempfile
import unittest
from pathlib import Path

from organize import organize_folder


class TestOrganizeFolder(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.folder = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_moves_file_into_category_folder(self):
        (self.folder / "photo.jpg").write_text("x")
        organize_folder(self.folder)
        self.assertTrue((self.folder / "Images" / "photo.jpg").exists())
        self.assertFalse((self.folder / "photo.jpg").exists())

    def test_hidden_files_are_ignored(self):
        (self.folder / ".secret.txt").write_text("x")
        organize_folder(self.folder)
        self.assertTrue((self.folder / ".secret.txt").exists())
        self.assertFalse((self.folder / "Documents").exists())

    def test_subfolders_are_not_entered(self):
        sub = self.folder / "sub"
        sub.mkdir()
        (sub / "inner.pdf").write_text("x")
        organize_folder(self.folder)
        self.assertTrue((sub / "inner.pdf").exists())

    def test_dry_run_moves_nothing(self):
        (self.folder / "photo.jpg").write_text("x")
        organize_folder(self.folder, dry_run=True)
        self.assertTrue((self.folder / "photo.jpg").exists())
        self.assertFalse((self.folder / "Images").exists())

    def test_existing_file_is_never_overwritten(self):
        (self.folder / "Images").mkdir()
        (self.folder / "Images" / "photo.jpg").write_text("old")
        (self.folder / "photo.jpg").write_text("new")
        organize_folder(self.folder)
        old = (self.folder / "Images" / "photo.jpg").read_text()
        new = (self.folder / "Images" / "photo_1.jpg").read_text()
        self.assertEqual(old, "old")
        self.assertEqual(new, "new")

    def test_returns_summary_counts(self):
        (self.folder / "a.jpg").write_text("x")
        (self.folder / "b.png").write_text("x")
        (self.folder / "c.pdf").write_text("x")
        summary = organize_folder(self.folder)
        self.assertEqual(summary, {"Images": 2, "Documents": 1})


if __name__ == "__main__":
    unittest.main()
