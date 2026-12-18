#!/usr/bin/env python3
"""Write the make.fun entry file for the Black Opium kitchen perfumery bounty.

Deterministic, stdlib-only (program/v1 harness, no network): emits
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the directory if
missing, and asserts the 1-1000 character gate before writing.
"""

import os

GATE_MIN = 1
GATE_MAX = 1000

ENTRY = """Kitchen-Table Black Opium (40.0 g bottle)

Public notes only: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.

Weigh on a 0.1 g kitchen scale, base first:
Base: vanilla absolute 1.4 g, patchouli 0.6 g, cedarwood 0.5 g.
Heart: coffee absolute 1.6 g, jasmine absolute 1.0 g, orange blossom absolute 0.9 g.
Top: pear accord 0.8 g, pink pepper 0.4 g.
Oils total 7.2 g (about 18%); add perfumer's alcohol 32.8 g, swirl till clear: 40.0 g total.

Macerate 3-4 weeks cool and dark, shaking daily the first week; rest 2 days, filter through a coffee filter, decant.

Safety: patch test on the inner elbow for 24 h before wearing; keep away from flame; avoid eyes and broken skin.

If coffee reads harsh, stir in vanilla absolute 0.3 g, rest 5 more days: the bitter blast settles into a vanilla drydown.

Payoff: late-night kitchen, espresso cooling on the counter, the room gone sweet and dark - your little black bottle, next to the designer one.
"""


def output_dir() -> str:
    """Destination directory: $MAKEFUN_OUTPUT_DIR or /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    raw = os.path.expanduser(raw)
    if not os.path.isabs(raw):
        script_dir = os.path.dirname(os.path.abspath(__file__))
        raw = os.path.join(script_dir, raw)
    return raw


def main() -> None:
    text = ENTRY
    length = len(text)
    assert GATE_MIN <= length <= GATE_MAX, (
        f"entry is {length} chars, gate requires {GATE_MIN}-{GATE_MAX}")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {path} ({length} chars)")


if __name__ == "__main__":
    main()
