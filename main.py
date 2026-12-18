#!/usr/bin/env python3
"""Midnight pantry rescue card: sesame noodles with frozen peas and egg.

Prints nothing fancy -- it just writes the finished recipe card to the
output location the bounty expects. Everything is baked in, so the run
is deterministic and works completely offline.
"""

import os

CARD = """Sesame Noodles with Frozen Peas and Egg — 1 bowl, 8 minutes
Need: 85g noodles or spaghetti, 1 tbsp sesame oil or tahini, 1 tbsp soy sauce, 1 tsp vinegar, 1 tsp sugar, 80g frozen peas, 1 egg, 1/2 tsp chilli flakes, 1 garlic clove grated if you have it.
1. In your eating bowl mix sesame oil, soy, vinegar, sugar, chilli and garlic.
2. Boil noodles and peas together until noodles are just tender, about 3 minutes for instant noodles.
3. Before draining, add 100ml hot noodle water to the bowl and whisk until glossy.
4. Drain, toss noodles and peas in sauce 30 seconds. Rest 1 minute so sauce clings.
5. Top with a fried or soft-boiled egg if you want it heartier. Taste: vinegar for brightness, sugar for balance.
Pro tip: peas cook in the noodle water and sweeten the bowl — no extra pan, no extra washing-up.
"""


def check_card(text):
    """Refuse to emit a card that breaks the bounty format rules.

    The card must run 600-1000 characters, span several lines, and
    close with a pro tip. Anything else is a hard failure, so a bad
    edit can never slip through as a silent, malformed entry.
    """
    if not 600 <= len(text) <= 1000:
        raise ValueError(f"card length {len(text)} outside 600-1000 characters")
    lines = [line for line in text.splitlines() if line.strip()]
    if len(lines) < 3:
        raise ValueError("card must be multi-line")
    if not any(line.startswith("Pro tip:") for line in lines):
        raise ValueError('card is missing its "Pro tip:" line')
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("card must end with exactly one newline")


def output_path():
    """Prefer the shared /output mount; fall back to the current folder."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    check_card(CARD)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(CARD)


if __name__ == "__main__":
    main()
