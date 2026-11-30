# SPDX-License-Identifier: MIT
"""Fortune in One Breath — writes a single keepable fortune line."""

import os

FORTUNE = "Machines will finish your sentences; only you can mean them."


def main() -> None:
    assert 1 <= len(FORTUNE) <= 80 and FORTUNE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORTUNE)


if __name__ == "__main__":
    main()
