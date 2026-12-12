"""Entry for make.fun: Funniest Loading Screen Tip for Real Life.

Writes one loading-screen tip (single sentence, at most 25 words,
at most 160 characters) to /output/entry.txt.
"""

import os

TIP = (
    "Tip: adulthood is saying 'after this week, things calm down' "
    "every week, until the loading bar becomes the game."
)


def main() -> None:
    assert 1 <= len(TIP) <= 160, len(TIP)
    assert len(TIP.split()) <= 25, len(TIP.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == TIP


if __name__ == "__main__":
    main()
