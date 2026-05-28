"""Style configuration for each RAP genre."""

from dataclasses import dataclass


@dataclass(frozen=True)
class StyleConfig:
    name: str
    lines_per_verse: int
    rhyme_scheme: str        # "AABB" | "ABAB" | "AAAA"
    repeat_hook: bool
    description_zh: str
    description_en: str


STYLES: dict[str, StyleConfig] = {
    "trap": StyleConfig(
        name="Trap",
        lines_per_verse=4,
        rhyme_scheme="AABB",
        repeat_hook=True,
        description_zh="重 bass，短句，重复 hook",
        description_en="Heavy bass feel, short phrases, repetitive hook",
    ),
    "battle": StyleConfig(
        name="Battle",
        lines_per_verse=6,
        rhyme_scheme="AAAA",
        repeat_hook=False,
        description_zh="对抗性，押韵密集，语气强",
        description_en="Confrontational, dense rhymes, aggressive tone",
    ),
    "oldschool": StyleConfig(
        name="Old School",
        lines_per_verse=8,
        rhyme_scheme="ABAB",
        repeat_hook=False,
        description_zh="叙事性，较长句式，故事感强",
        description_en="Narrative style, longer sentences, storytelling focus",
    ),
}

VALID_STYLES = list(STYLES.keys())
