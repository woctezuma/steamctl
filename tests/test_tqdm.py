import pytest
from steamctl.utils.tqdm import fake_tqdm


class TestFakeTqdm:
    def test_starts_at_zero(self):
        assert fake_tqdm().n == 0

    def test_update_accumulates(self):
        t = fake_tqdm()
        t.update(5)
        t.update(3)
        assert t.n == 8

    def test_write_prints(self, capsys):
        t = fake_tqdm()
        t.write('hello')
        assert 'hello' in capsys.readouterr().out

    def test_refresh_and_close_are_noops(self):
        t = fake_tqdm()
        t.refresh()
        t.close()
