"""RAP lyric generator — CLI entry point."""

import argparse
import sys
import textwrap

from styles.config import STYLES, VALID_STYLES
from rhyme import detect


TEMPLATES: dict[str, list[str]] = {
    "trap": [
        "{theme}在我心里燃烧",
        "没有什么能让我煎熬",
        "一步一步向前跑",
        "站在顶端我骄傲",
    ],
    "battle": [
        "你以为你懂{theme}，其实你什么都不是",
        "我的{theme}像刀锋，字字划破你的意志",
        "站出来，别躲着，{theme}面前没有秘密",
        "输了就认，这就是{theme}的道理",
        "我不需要证明，{theme}早已写进历史",
        "你的回合结束了，这是我的{theme}传奇",
    ],
    "oldschool": [
        "从小街道走向{theme}的远方",
        "那些岁月里藏着我的理想",
        "风吹过{theme}的每一个角落",
        "我用声音记录这段时光",
        "{theme}教会我坚持与担当",
        "每一句歌词都是我的力量",
        "回望来时路，{theme}依然闪光",
        "这就是我，永远不会彷徨",
    ],
}


def generate(theme: str, style: str) -> str:
    """Generate a verse for the given theme and style."""
    if style not in VALID_STYLES:
        raise ValueError(f"Unknown style '{style}'. Choose from: {VALID_STYLES}")

    cfg = STYLES[style]
    lines = [l.format(theme=theme) for l in TEMPLATES[style]]
    verse = "\n".join(lines)

    result = detect(verse)

    hook = f"\n[Hook]\n{lines[0]}\n{lines[0]}\n" if cfg.repeat_hook else ""

    return (
        f"[{cfg.name}] — Theme: {theme}\n"
        f"Rhyme scheme: {result['scheme']}\n"
        f"{'─' * 30}\n"
        f"{verse}"
        f"{hook}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="🎤 RAP Lyric Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            styles:
              trap      Heavy bass, short phrases, repetitive hook
              battle    Confrontational, dense rhymes, aggressive tone
              oldschool Narrative style, longer sentences
        """),
    )
    parser.add_argument("--theme", required=True, help="Topic of the lyrics (e.g. 自由)")
    parser.add_argument(
        "--style",
        choices=VALID_STYLES,
        default="trap",
        help="RAP style (default: trap)",
    )
    args = parser.parse_args()

    try:
        print(generate(args.theme, args.style))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
