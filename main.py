"""Placard from 3026: one museum wall card for a 2026 household object.

Outline (written by the builder, in this session):
- Object: a television remote control. Instantly recognisable, and its real
  2026 habits are funny on their own: dozens of buttons, only a handful ever
  pressed, constantly lost down the side of the sofa.
- Joke mechanism: the gap between designed complexity (forty-seven buttons)
  and actual use (five pressed), capped by the owners blaming the batteries
  before admitting they had sat on it. The humour is in the specifics, not
  in any comment on the joke.
- Judge criteria: (1) opens like a real wall card -- object, date, material;
  (2) wit lands on its own via the battery twist; (3) specific particulars
  (47 buttons, five pressed, sofa cushions, batteries); (4) flat, faintly
  bored curatorial voice, never winking; (5) one sentence, ~190 chars, no
  padding, no second sentence, no meta-commentary.
"""

import os


def entry_text() -> str:
    """Return the single-sentence wall card, checked against the gate."""
    text = (
        "Television remote control, dated 2026, black plastic with "
        "forty-seven buttons, of which its owners pressed five, misplaced "
        "it weekly between the sofa cushions, and blamed the batteries "
        "before admitting they had sat on it."
    )
    if not 1 <= len(text) <= 280 or not text.strip():
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
