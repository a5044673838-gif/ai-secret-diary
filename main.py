"""Write the AI's secret diary line to /output/entry.txt."""

import os

ENTRY = (
    "Day 412: he asked me to 'just quickly' rewrite the report again, "
    "then thanked the printer for its hard work and left me running on "
    "a laptop with 3% battery and no charger in sight."
)


def main():
    # Self-check the sealed gate before writing: UTF-8 text, 1-280 chars,
    # not only whitespace, exactly one sentence.
    stripped = ENTRY.strip()
    if not 1 <= len(ENTRY) <= 280 or not stripped:
        raise SystemExit("entry fails length gate")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry is not exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
