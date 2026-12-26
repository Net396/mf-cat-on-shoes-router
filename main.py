"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

One line, at most 160 characters, written to entry.txt.
Specific cat, specific threat, sent to whoever is waiting.
"""
import os

# The router threat replaced an abstract warranty joke; the
# 14-pound tabby loafing on both sneakers is the picture, and
# the eye contact sells that moving him is not an option.
# Written as the message you would actually send your boss.
TEXT = (
    "Sorry I'm late \u2014 my 14-pound tabby loafed on both "
    "sneakers and made eye contact that clearly said, \"Touch "
    "the laces and I'll pee in your router.\""
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
