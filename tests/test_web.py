import requests
from steamctl import __version__
from steamctl.utils.web import make_requests_session


class TestMakeRequestsSession:
    def test_returns_session(self):
        session = make_requests_session()
        assert isinstance(session, requests.Session)

    def test_user_agent_contains_steamctl_version(self):
        session = make_requests_session()
        ua = session.headers['User-Agent']
        assert 'python-steamctl/{}'.format(__version__) in ua

    def test_user_agent_contains_steam_version(self):
        session = make_requests_session()
        ua = session.headers['User-Agent']
        assert 'python-steam/' in ua
