"""Alarm-clock entry: validate the 5 a.m. wake-up text and write /output/entry.txt."""
import os

ENTRY = "Wake up. Yesterday-you set me with total confidence, and I refuse to be the only one who believed him."
MAX_CHARS = 140

def validate(text):
    assert text and text.strip() == text, "entry must be non-empty, no outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert text.endswith(".") and not text.endswith(".."), "entry must end with exactly one period"
    return text

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(ENTRY) + "\n")

if __name__ == "__main__":
    main()
