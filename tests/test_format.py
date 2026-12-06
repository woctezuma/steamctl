import pytest
from steamctl.utils.format import fmt_size, fmt_duration, fmt_datetime, print_table


class TestFmtSize:
    def test_bytes(self):
        assert fmt_size(0) == "0 B"
        assert fmt_size(512) == "512 B"
        assert fmt_size(999) == "999 B"

    def test_kilobytes(self):
        assert fmt_size(1000) == "1 KB"
        assert fmt_size(1500) == "2 KB"

    def test_megabytes(self):
        assert fmt_size(1000**2) == "1 MB"
        assert fmt_size(1500000) == "2 MB"

    def test_gigabytes(self):
        assert fmt_size(1000**3) == "1 GB"
        assert fmt_size(5 * 1000**3) == "5 GB"

    def test_terabytes(self):
        assert fmt_size(1000**4) == "1 TB"

    def test_decimal_places(self):
        assert fmt_size(1500, decimal_places=1) == "1.5 KB"
        assert fmt_size(1234567, decimal_places=2) == "1.23 MB"


class TestFmtDuration:
    def test_seconds_only(self):
        assert fmt_duration(0) == "0s"
        assert fmt_duration(30) == "30s"
        assert fmt_duration(59) == "59s"

    def test_minutes(self):
        assert fmt_duration(60) == "1m 0s"
        assert fmt_duration(125) == "2m 5s"

    def test_hours_and_minutes(self):
        assert fmt_duration(3660) == "1h 1m 0s"
        assert fmt_duration(7384) == "2h 3m 4s"

    def test_exact_hour_edge_case(self):
        assert fmt_duration(3600) == "0s"


class TestFmtDatetime:
    def test_utc_format(self):
        result = fmt_datetime(0, utc=True)
        assert result == "1970-01-01 00:00:00 UTC"

    def test_utc_timestamp(self):
        result = fmt_datetime(1609459200, utc=True)
        assert result == "2021-01-01 00:00:00 UTC"


class TestPrintTable:
    def test_basic_table(self, capsys):
        rows = [["Alice", "25"], ["Bob", "30"]]
        print_table(rows, column_names=["Name", "Age"])
        captured = capsys.readouterr()
        assert "Name" in captured.out
        assert "Age" in captured.out
        assert "Alice" in captured.out
        assert "Bob" in captured.out

    def test_right_justified_column(self, capsys):
        rows = [["Alice", "25"], ["Bob", "300"]]
        print_table(rows, column_names=["Name", ">Age"])
        captured = capsys.readouterr()
        assert "Age" in captured.out

    def test_single_row(self, capsys):
        print_table([["test"]], column_names=["Col"])
        captured = capsys.readouterr()
        assert "test" in captured.out
        assert "Col" in captured.out
