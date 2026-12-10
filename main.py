"""Forecast entry: Bitcoin plus AI, looking at 2027."""

import os

# The forecast, in a single line.
ENTRY = "By Dec 31, 2027, one AI agent will publicly run its own Bitcoin wallet for 30 days, paying for compute with no human approving each payment — and spend most of it arguing."


def write_output():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_output()
