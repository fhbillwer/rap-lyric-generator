"""Mandarin rhyme detection engine based on pinyin finals."""

from pypinyin import pinyin, Style

FINALS_MAP = {
    "a": "a", "o": "o", "e": "e",
    "ai": "ai", "ei": "ei", "ao": "ao", "ou": "ou",
    "an": "an", "en": "en", "ang": "ang", "eng": "eng", "ong": "ong",
    "ia": "a", "ie": "e", "iao": "ao", "iou": "ou",
    "ian": "an", "in": "in", "iang": "ang", "ing": "ing", "iong": "ong",
    "ua": "a", "uo": "o", "uai": "ai", "uei": "ei",
    "uan": "an", "uen": "en", "uang": "ang", "ueng": "eng",
    "ve": "e", "van": "an", "vn": "in",
}


def get_final(char: str) -> str | None:
    """Return the rhyme final for a single Chinese character, or None."""
    result = pinyin(char, style=Style.FINALS, errors="ignore")
    if not result or not result[0][0]:
        return None
    raw = result[0][0]
    return FINALS_MAP.get(raw, raw)


def get_line_final(line: str) -> tuple[str, str | None]:
    """Return the last character and its final for a lyric line."""
    stripped = line.rstrip()
    if not stripped:
        return ("", None)
    last_char = stripped[-1]
    return (last_char, get_final(last_char))


def detect(lyrics: str) -> dict:
    """
    Detect rhyme scheme in a lyrics block.

    Returns a dict with:
      lines  — per-line analysis (text, last_char, final)
      groups — final -> list of line indices that share it
      scheme — letter pattern e.g. "AABB" or "ABAB"
    """
    lines = [l for l in lyrics.splitlines() if l.strip()]
    analyzed = []
    for line in lines:
        last_char, final = get_line_final(line)
        analyzed.append({"text": line, "last_char": last_char, "final": final})

    groups: dict[str, list[int]] = {}
    for i, item in enumerate(analyzed):
        f = item["final"]
        if f:
            groups.setdefault(f, []).append(i)

    label_map: dict[str, str] = {}
    counter = 0
    scheme_chars = []
    for item in analyzed:
        f = item["final"]
        if f and f not in label_map:
            label_map[f] = chr(ord("A") + counter)
            counter += 1
        scheme_chars.append(label_map.get(f, "-"))

    return {
        "lines": analyzed,
        "groups": groups,
        "scheme": "".join(scheme_chars),
    }


if __name__ == "__main__":
    sample = "我在江湖中游走\n没有人能让我低头\n风雨里我继续前行\n只为心中那道光"
    result = detect(sample)
    print(f"Scheme: {result['scheme']}")
    for item in result["lines"]:
        print(f"  [{item['last_char']} / {item['final']}] {item['text']}")
