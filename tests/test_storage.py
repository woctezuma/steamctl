import pytest
import os
from steamctl.utils.storage import (
    sanitizerelpath, ensure_dir, normpath, FileBase, SqliteDict,
)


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


class TestNormpath:
    def test_converts_backslashes(self):
        if os.sep == '/':
            assert normpath('foo\\bar') == os.path.normpath('foo/bar')

    def test_normalizes_dot_segments(self):
        assert normpath('foo/./bar') == os.path.normpath('foo/./bar')


class TestFileBase:
    @pytest.fixture
    def file_cls(self, tmp_path):
        class TmpFile(FileBase):
            _root_path = str(tmp_path)
        return TmpFile

    def test_write_then_read_text(self, file_cls):
        f = file_cls('sub/file.txt')
        assert not f.exists()
        f.write_text('hello')
        assert f.exists()
        assert f.read_text() == 'hello'

    def test_read_text_missing_file(self, file_cls):
        assert file_cls('missing.txt').read_text() is None

    def test_write_then_read_json(self, file_cls):
        f = file_cls('data.json')
        data = {'b': 2, 'a': 1}
        f.write_json(data)
        assert f.read_json() == data

    def test_read_json_missing_file(self, file_cls):
        assert file_cls('missing.json').read_json() is None

    def test_remove(self, file_cls):
        f = file_cls('gone.txt')
        f.write_text('bye')
        f.remove()
        assert not f.exists()

    def test_remove_missing_file(self, file_cls):
        file_cls('never_existed.txt').remove()

    def test_repr(self, file_cls):
        assert repr(file_cls('x.txt', mode='w')) == "TmpFile('x.txt', mode='w')"


class TestSqliteDict:
    def test_set_get_string(self):
        d = SqliteDict(':memory:')
        d[1] = 'one'
        assert d[1] == 'one'
        assert len(d) == 1

    def test_dict_roundtrip(self):
        d = SqliteDict(':memory:')
        d[2] = {'a': 1}
        assert d[2] == {'a': 1}

    def test_missing_key_raises(self):
        d = SqliteDict(':memory:')
        with pytest.raises(KeyError):
            d[99]

    def test_get_default(self):
        d = SqliteDict(':memory:')
        assert d.get(99) is None
        assert d.get(99, 'default') == 'default'

    def test_invalid_type_raises(self):
        d = SqliteDict(':memory:')
        with pytest.raises(TypeError):
            d[1] = 123

    def test_items_ordered_by_key(self):
        d = SqliteDict(':memory:')
        d[3] = 'three'
        d[1] = 'one'
        d[2] = 'two'
        assert list(d.items()) == [(1, 'one'), (2, 'two'), (3, 'three')]

    def test_persistence(self, tmp_path):
        path = str(tmp_path / 'test.sqlite3')
        d = SqliteDict(path)
        d[1] = 'one'
        d.commit()
        assert SqliteDict(path)[1] == 'one'

    def test_repr(self):
        assert repr(SqliteDict(':memory:')) == "SqliteDict(path=':memory:')"
