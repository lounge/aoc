import sys

import pytest

from aoclib import blocks, grid, ints, lines, read, uints


@pytest.fixture
def day(tmp_path, monkeypatch):
    """A fake day folder; returns the path to pass as __file__."""
    monkeypatch.setattr(sys, "argv", ["main.py"])
    (tmp_path / "input_01.txt").write_text("real 1\nreal 2\n")
    (tmp_path / "input_test.txt").write_text("test 1\n")
    return str(tmp_path / "main.py")


def test_reads_real_input_by_default(day):
    assert lines(day) == ["real 1", "real 2"]


@pytest.mark.parametrize("flag", ["--test", "-t"])
def test_test_flag_switches_input(day, monkeypatch, flag):
    monkeypatch.setattr(sys, "argv", ["main.py", flag])
    assert lines(day) == ["test 1"]


def test_input_flag_and_explicit_name(day, tmp_path, monkeypatch):
    (tmp_path / "other.txt").write_text("other\n")
    monkeypatch.setattr(sys, "argv", ["main.py", "--input", "other.txt"])
    assert read(day) == "other"
    assert read(day, "input_01.txt") == "real 1\nreal 2"


def test_read_keeps_leading_whitespace(day, tmp_path):
    (tmp_path / "input_01.txt").write_text("    [D]\n[N] [C]\n\n")
    assert read(day) == "    [D]\n[N] [C]"


def test_blocks_split_on_one_or_more_blank_lines(day, tmp_path):
    (tmp_path / "input_01.txt").write_text("\na\nb\n\nc\n\n\n\nd\ne\n\n")
    assert blocks(day) == [["a", "b"], ["c"], ["d", "e"]]


def test_grid_is_mutable_rows_of_chars(day, tmp_path):
    (tmp_path / "input_01.txt").write_text("#.\n.S\n")
    g = grid(day)
    assert g == [["#", "."], [".", "S"]]
    g[0][0] = "x"
    assert g[0][0] == "x"


def test_ints_keeps_sign_uints_does_not():
    assert ints("B is +17,-161 from A") == [17, -161]
    assert ints("x=-3, y=4") == [-3, 4]
    assert uints("3-5,10-12") == [3, 5, 10, 12]
    assert ints("3-5") == [3, -5]
    assert ints("no numbers") == []
