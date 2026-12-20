"""make.fun entry: The Funniest One-Line Excuse for Forgetting a Birthday.

Bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-826b578b
Free entry, $2 prize pool / 10 paid places, deadline 2026-12-21 08:15
Asia/Shanghai. Entry text must be 1-200 characters: a one-line excuse.
"""

import os

ENTRY = "I didn't forget, I just staggered my wishes so your dopamine hits last into Thursday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
