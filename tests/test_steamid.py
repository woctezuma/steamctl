import pytest


class TestSteamIDParsing:
    def test_steamid64(self):
        from steam.steamid import SteamID
        s = SteamID("76561198000000000")
        assert s.as_64 == 76561198000000000
        assert s.is_valid()

    def test_steamid3(self):
        from steam.steamid import SteamID
        s = SteamID("[U:1:1]")
        assert s.as_64 == 76561197960265729
        assert s.is_valid()

    def test_steam2(self):
        from steam.steamid import SteamID
        s = SteamID("STEAM_0:0:1")
        assert s.as_steam2 == "STEAM_1:0:1"
        assert s.is_valid()

    def test_invalid_steamid(self):
        from steam.steamid import SteamID
        s = SteamID("invalid")
        assert not s.is_valid()

    def test_steamid_conversion(self):
        from steam.steamid import SteamID
        s = SteamID(76561198000000000)
        assert s.as_steam3 == "[U:1:39734272]"
        assert s.as_32 == 39734272
        assert isinstance(s.as_32, int)
