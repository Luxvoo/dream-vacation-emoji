import os
import sys

EMOJI = "\U0001F3DD\uFE0F"


def main() -> None:
    assert 1 <= len(EMOJI) <= 8
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
