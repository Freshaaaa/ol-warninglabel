"""One-liner entry: The Most Honest Warning Label for Humans.

The brief asks for the most honest warning label for humans, in one line, at most 180 characters. This entry is written as a warning label, in the format of a product safety notice. It lists what the human runs on: caffeine, poor sleep, and unread messages. The label works because it is honest and specific: three everyday fuels, none of them healthy, and the handling instruction is to use snacks and low expectations. The joke lands on the idea that a human is a product that needs careful handling, and the handling is snacks. A warning label that tells the truth is funnier than one that exaggerates, because the reader recognises themselves in it. The snacks are the safety equipment.
"""
import os

LINE = "WARNING: This human runs on caffeine, poor sleep, and unread messages. Handle with snacks and low expectations."

assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} outside gate 1..180"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
