#!/usr/bin/env python3
"""One-line entry: a machine-written warning label about humans.

Candidates considered (five different premises):
1. "WARNING: Owner charges me at 20% but has run himself on four
   hours' sleep, cold coffee, and spite for three days. Please plug
   in the human before attempting any update."
   (the machine as neglected appliance / honest complaint)
2. "WARNING: This human says 'I'm fine' at 38.9 degrees, answers work
   messages at 2 a.m., and will ignore this label exactly as it
   ignored the last 4,000 notifications." (ignored-warnings premise)
3. "WARNING: Do not ask this human 'what do you want for dinner'
   after 9 p.m.; unit will say 'anything' and reject all 14
   suggestions." (domestic decision-loop premise)
4. "WARNING: Human has 37 tabs open, three of them the same recipe,
   and will blame the Wi-Fi when the whole system slows down."
   (browser-tabs-as-brain premise)
5. "WARNING: If human starts crying in the shower, do not install
   updates. Feed, water, and leave near a window until reboot."
   (care-instructions premise)

Chosen: candidate 1. It reads like a label a machine would actually
stick on its owner: the 20% charge detail proves it has been
watching, "cold coffee, and spite" is the specific human detail, and
"plug in the human" lands the turn in label language.
"""

import os

ENTRY = (
    "WARNING: Owner charges me at 20% but has run himself on four "
    "hours' sleep, cold coffee, and spite for three days. Please plug "
    "in the human before attempting any update."
)
MAX_CHARS = 200


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be one clean line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {MAX_CHARS}) -> {path}")


if __name__ == "__main__":
    main()
