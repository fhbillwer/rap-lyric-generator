"""Tests for the multi-style lyric generator."""

import pytest
from generate import generate
from styles.config import STYLES, VALID_STYLES


class TestStyleConfig:
    def test_all_styles_present(self):
        assert set(VALID_STYLES) == {"trap", "battle", "oldschool"}

    def test_config_is_frozen(self):
        cfg = STYLES["trap"]
        with pytest.raises(Exception):
            cfg.name = "changed"  # type: ignore

    def test_each_style_has_description(self):
        for style in STYLES.values():
            assert style.description_en
            assert style.description_zh


class TestGenerate:
    def test_trap_output_contains_theme(self):
        output = generate("自由", "trap")
        assert "自由" in output

    def test_battle_output_contains_theme(self):
        output = generate("力量", "battle")
        assert "力量" in output

    def test_oldschool_output_contains_theme(self):
        output = generate("梦想", "oldschool")
        assert "梦想" in output

    def test_trap_includes_hook(self):
        output = generate("自由", "trap")
        assert "[Hook]" in output

    def test_battle_has_no_hook(self):
        output = generate("力量", "battle")
        assert "[Hook]" not in output

    def test_oldschool_has_no_hook(self):
        output = generate("梦想", "oldschool")
        assert "[Hook]" not in output

    def test_output_includes_scheme(self):
        output = generate("自由", "trap")
        assert "Rhyme scheme:" in output

    def test_invalid_style_raises(self):
        with pytest.raises(ValueError, match="Unknown style"):
            generate("自由", "invalid")

    def test_all_valid_styles_run(self):
        for style in VALID_STYLES:
            output = generate("青春", style)
            assert "青春" in output
