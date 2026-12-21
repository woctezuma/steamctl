import pytest
from steamctl.utils.prompt import pmt_confirmation, pmt_input


class TestPmtConfirmation:
    def test_yes(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: 'y')
        assert pmt_confirmation('Continue?') is True

    def test_no(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: 'no')
        assert pmt_confirmation('Continue?') is False

    def test_case_insensitive(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: 'YES')
        assert pmt_confirmation('Continue?') is True

    def test_default_yes_on_empty(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: '')
        assert pmt_confirmation('Continue?', default_yes=True) is True

    def test_default_no_on_empty(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: '')
        assert pmt_confirmation('Continue?', default_yes=False) is False

    def test_empty_without_default_reprompts(self, monkeypatch):
        responses = iter(['', 'yes'])
        monkeypatch.setattr('builtins.input', lambda prompt: next(responses))
        assert pmt_confirmation('Continue?') is True


class TestPmtInput:
    def test_returns_response(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: 'hello')
        assert pmt_input('Enter text:') == 'hello'

    def test_regex_match(self, monkeypatch):
        monkeypatch.setattr('builtins.input', lambda prompt: 'abc123')
        assert pmt_input('Enter:', regex=r'^\w+$') == 'abc123'

    def test_regex_reprompts_until_match(self, monkeypatch):
        responses = iter(['not valid!', 'ok'])
        monkeypatch.setattr('builtins.input', lambda prompt: next(responses))
        assert pmt_input('Enter:', regex=r'^\w+$') == 'ok'
