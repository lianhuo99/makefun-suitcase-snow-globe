#!/usr/bin/env python3
"""A Snow Globe to Raise.

One line spoken by a suitcase right after the trip.
This program writes that line to entry.txt and prints it.
No network, no randomness, no secrets.
"""

import os

# Why this line: numbers up front (four outfits, two
# days), the same-hoodie recognition everyone knows, and
# the snow globe the suitcase now has to raise as the
# fresh turn in the last clause. Inside 160 characters.
# Revision pass: re-read against the tenants and Toblerone
# finalists; the snow globe turn is fresher, wording stays.
ENTRY = (
    "You packed four outfits for two days, then wore the "
    "same hoodie and bought a snow globe I now have to raise."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
