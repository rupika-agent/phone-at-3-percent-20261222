"""Entry for make.fun: Your Phone at 3%: A One-Line Comedy Contest.

Writes one original funny sentence, spoken by a phone whose battery has
just hit 3% and is about to die, to /output/entry.txt.
"""

import os

LINE = "3% left. I gave you my whole life, and you're spending my last breath checking if your ex viewed your story."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
