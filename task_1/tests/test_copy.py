import unittest
import tempfile
import shutil
from pathlib import Path
import unittest.mock as mock

from task_1.src.main import copy


class CopyTest(unittest.TestCase):
    def setUp(self) -> None:

        self.src_dir = Path(tempfile.mkdtemp())
        (self.src_dir / "root.txt").write_text("root content")
        sub = self.src_dir / "subdir"
        sub.mkdir()
        (sub / "a.txt").write_text("a content")

        self.target_dir = Path(tempfile.mkdtemp())

    def tearDown(self) -> None:
        shutil.rmtree(self.src_dir)
        shutil.rmtree(self.target_dir)

    def test_copy_copies_files_and_directories(self):
        copy(self.src_dir, self.target_dir)

        # main.copy places files under a folder named by suffix (e.g. '.txt')
        root_copied = self.target_dir / ".txt" / "root.txt"
        sub_copied = self.target_dir / "subdir" / ".txt" / "a.txt"

        self.assertTrue(root_copied.exists())
        self.assertTrue(sub_copied.exists())
        self.assertEqual(root_copied.read_text(), "root content")
        self.assertEqual(sub_copied.read_text(), "a content")

    def test_copy_handles_permission_error_gracefully(self):
        # create a file
        bad = self.src_dir / "bad.txt"
        bad.write_text("secret")

        # simulate permission denied by forcing shutil.copy to raise PermissionError
        with mock.patch(
            "task_1.src.main.shutil.copy",
            side_effect=PermissionError("Permission denied"),
        ):
            # copy should NOT raise; it catches and handles the error
            try:
                copy(self.src_dir, self.target_dir)
            except PermissionError:
                self.fail("copy() should handle PermissionError gracefully")

        # verify the inaccessible file was not copied
        bad_copied = self.target_dir / ".txt" / "bad.txt"
        self.assertFalse(bad_copied.exists())
