#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os

LETTER = """Dear friend,

I know that 2 a.m. feeling: phone glowing, red number shrinking, thumb hovering over sell while your stomach does the math your brain won't say out loud. I have sat exactly there, ashamed of money I could not afford to be careless with.

Here is the one thing I kept: treat this as tuition, not a verdict. Next time, use an amount small enough that being wrong teaches you instead of evicting you from the game. That is not weakness. That is how you stay long enough to learn.

You are not behind, and you are not foolish for starting. Put the phone down tonight. Eat something, please. No fixing it tonight; we will look at it together tomorrow, calmly.

— me
"""


def main() -> None:
    body = LETTER.strip()
    if not 1 <= len(body) <= 700:
        raise ValueError(f"letter is {len(body)} characters; cap is 700")
    text = body + "\n"
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
