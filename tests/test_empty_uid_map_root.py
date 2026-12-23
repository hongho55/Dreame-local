"""Regression tests for map lookup after a restart before UID discovery."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dreame_local" / "app"))
from device import upload_root


class EmptyUidMapRootTests(unittest.TestCase):
    def test_empty_uid_resolves_existing_robot_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            folder = data / "uploads" / "ali_dreame" / "robot-uid" / "1"
            folder.mkdir(parents=True)
            (folder / "9.frame").write_text("map")
            self.assertEqual(upload_root(data, "", "1"), folder)

    def test_known_uid_remains_strict(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp)
            expected = data / "uploads" / "ali_dreame" / "u" / "1"
            self.assertEqual(upload_root(data, "u", "1"), expected)


if __name__ == "__main__":
    unittest.main()
