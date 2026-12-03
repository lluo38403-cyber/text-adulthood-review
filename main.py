"""Adulthood, Reviewed in One Sentence: a product review of being an adult."""

import os

ENTRY = "One star. Advertised as freedom, but it is mostly bills, laundry, and pretending you understood the meeting."

assert ENTRY.strip() and len(ENTRY) <= 160 and len(ENTRY.split()) <= 25 and "\n" not in ENTRY

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
