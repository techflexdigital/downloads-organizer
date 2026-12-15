import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from organize import category_for, load_config, main, organize_folder


class ConfigTestCase(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.target = self.root / "target"
        self.target.mkdir()

    def tearDown(self):
        self.tmp.cleanup()

    def write_config(self, text):
        path = self.root / "types.json"
        path.write_text(text)
        return path


class TestLoadConfig(ConfigTestCase):

    def test_valid_file_returns_mapping(self):
        path = self.write_config('{"psd": "Design", "py": "Code"}')
        self.assertEqual(load_config(path), {"psd": "Design", "py": "Code"})

    def test_keys_are_lowercased_and_dot_stripped(self):
        path = self.write_config('{".PSD": "Design"}')
        self.assertEqual(load_config(path), {"psd": "Design"})

    def test_missing_file_raises(self):
        with self.assertRaises(ValueError):
            load_config(self.root / "nope.json")

    def test_invalid_json_error_names_the_file(self):
        path = self.write_config("{not json")
        with self.assertRaises(ValueError) as ctx:
            load_config(path)
        self.assertIn("types.json", str(ctx.exception))

    def test_json_that_is_not_an_object_raises(self):
        path = self.write_config("[1, 2, 3]")
        with self.assertRaises(ValueError):
            load_config(path)

    def test_non_text_value_raises(self):
        path = self.write_config('{"psd": 5}')
        with self.assertRaises(ValueError):
            load_config(path)


class TestCategoryForCustom(ConfigTestCase):

    def test_custom_adds_a_new_type(self):
        self.assertEqual(category_for("logo.psd", {"psd": "Design"}), "Design")

    def test_custom_overrides_builtin(self):
        self.assertEqual(category_for("a.jpg", {"jpg": "Photos"}), "Photos")

    def test_builtin_still_applies_when_custom_given(self):
        self.assertEqual(category_for("a.pdf", {"psd": "Design"}), "Documents")

    def test_no_custom_behaves_as_before(self):
        self.assertEqual(category_for("a.jpg"), "Images")


class TestOrganizeWithCustom(ConfigTestCase):

    def test_custom_mapping_moves_file_to_custom_folder(self):
        (self.target / "logo.psd").write_text("x")
        organize_folder(self.target, custom={"psd": "Design"})
        self.assertTrue((self.target / "Design" / "logo.psd").exists())


class TestConfigCli(ConfigTestCase):

    def run_main(self, args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            main(args)
        return out.getvalue()

    def test_cli_applies_config(self):
        (self.target / "logo.psd").write_text("x")
        config = self.write_config('{"psd": "Design"}')
        self.run_main([str(self.target), "--config", str(config)])
        self.assertTrue((self.target / "Design" / "logo.psd").exists())

    def test_cli_invalid_config_exits_2_and_moves_nothing(self):
        (self.target / "logo.psd").write_text("x")
        config = self.write_config("{bad")
        with self.assertRaises(SystemExit) as ctx:
            self.run_main([str(self.target), "--config", str(config)])
        self.assertEqual(ctx.exception.code, 2)
        self.assertTrue((self.target / "logo.psd").exists())

    def test_cli_missing_config_exits_2_and_moves_nothing(self):
        (self.target / "logo.psd").write_text("x")
        missing = self.root / "nope.json"
        with self.assertRaises(SystemExit) as ctx:
            self.run_main([str(self.target), "--config", str(missing)])
        self.assertEqual(ctx.exception.code, 2)
        self.assertTrue((self.target / "logo.psd").exists())


if __name__ == "__main__":
    unittest.main()
