"""The Hundred-Play Pitch Jam — entry program.

Writes one four-line game pitch to /output/entry.txt.
Gate: UTF-8 text, 1 to 800 characters; the brief asks for exactly
four lines (Name, Hook, Core loop, Why replay) within 120 words.
"""

import os

PITCH_LINES = [
    "Name: One-Minute Heist",
    "Hook: You have sixty seconds to rob a vault that rebuilds itself "
    "the moment the timer dies, and its guards remember you.",
    "Core loop: Case the room, grab one treasure, and sprint for the "
    "exit before the layout reshuffles and the doors move.",
    "Why replay: Every run deals a new layout, new patrols and new "
    "loot, and the guards keep the last trick you used, so "
    "yesterday's perfect route is today's trap.",
]


def main() -> None:
    text = "\n".join(PITCH_LINES)
    words = len(text.split())
    assert len(PITCH_LINES) == 4, "the pitch must be exactly four lines"
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} characters"
    assert words <= 120, f"pitch is {words} words"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt ({len(text)} characters, {words} words)")


if __name__ == "__main__":
    main()
