"""Tests for the rhyme detection engine."""

import pytest
from rhyme import detect, get_final, get_line_final


class TestGetFinal:
    def test_known_final(self):
        assert get_final("头") == "ou"

    def test_ang_final(self):
        assert get_final("光") == "ang"

    def test_non_chinese_returns_none(self):
        assert get_final("A") is None


class TestGetLineFinal:
    def test_returns_last_char_and_final(self):
        char, final = get_line_final("没有人能让我低头")
        assert char == "头"
        assert final == "ou"

    def test_empty_line(self):
        char, final = get_line_final("")
        assert char == ""
        assert final is None

    def test_trailing_whitespace_stripped(self):
        char, final = get_line_final("低头  ")
        assert char == "头"


class TestDetect:
    def test_scheme_aabb(self):
        lyrics = "我在江湖中游走\n没有人能让我低头\n风雨里我继续前行\n只为心中那道光"
        result = detect(lyrics)
        assert len(result["lines"]) == 4
        assert isinstance(result["scheme"], str)
        assert len(result["scheme"]) == 4

    def test_groups_by_final(self):
        lyrics = "我在江湖中游走\n没有人能让我低头\n风雨里我继续前行\n只为心中那道光"
        result = detect(lyrics)
        assert isinstance(result["groups"], dict)

    def test_rhyming_lines_share_label(self):
        # 头(ou) and 走(ou) should share the same scheme letter
        lyrics = "我一直向前走\n没有人能让我低头"
        result = detect(lyrics)
        assert result["scheme"][0] == result["scheme"][1]

    def test_empty_lines_skipped(self):
        lyrics = "低头\n\n游走"
        result = detect(lyrics)
        assert len(result["lines"]) == 2
