import pytest
import os
from steamctl.utils.storage import sanitizerelpath, ensure_dir


class TestSanitizeRelPath:
    def test_normal_path(self):
        assert sanitizerelpath("foo/bar.txt") == os.path.join("foo", "bar.txt")

    def test_strips_leading_slash(self):
        result = sanitizerelpath("/etc/passwd")
        assert not result.startswith("/")

    def test_strips_parent_refs(self):
        result = sanitizerelpath("../../etc/passwd")
        assert ".." not in result.split(os.sep)

    def test_empty_path(self):
        assert sanitizerelpath("") == "."


class TestEnsureDir:
    def test_creates_parent_dirs(self, tmp_path):
        target = tmp_path / "a" / "b" / "c.txt"
        ensure_dir(str(target))
        assert (tmp_path / "a" / "b").is_dir()

    def test_existing_dir(self, tmp_path):
        target = tmp_path / "existing.txt"
        ensure_dir(str(target))
        assert tmp_path.is_dir()
