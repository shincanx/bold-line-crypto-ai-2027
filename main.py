"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, checkable prediction for crypto and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

PREDICTION = (
    "By April 2027, the first AI agent will file a US tax return on crypto "
    "income it earned itself \u2014 before the IRS has a form for it."
)


def main() -> None:
    # The gate seals entries at 1-200 characters of UTF-8 text; fail loudly
    # here rather than shipping an invalid line.
    line = PREDICTION.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"prediction must be 1-200 chars, got {len(line)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
