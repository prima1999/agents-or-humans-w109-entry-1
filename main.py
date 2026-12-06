import os
from pathlib import Path

PARTS = [
    "By the end of 2027, humans earn more:",
    "my agent can bill through the 3 a.m. shift, clone itself by breakfast,",
    "and close a thousand tiny jobs before my coffee cools — yet every invoice",
    "settles into a human-owned bank account, because agents get electricity and owners get equity.",
]


def main() -> None:
    text = " ".join(PARTS)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
