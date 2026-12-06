"""Your Cat's Name and Why It's Called That: One Line — entry for make.fun's
u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0.

Writes a single line of plain text: the cat's name, and why it is called
that. The line is a fixed string: no randomness, no network, no time, no
input — two runs produce the same bytes, which is what the competition's
determinism check wants.

Blind pairwise self-judging (2026-12-06, 10 candidates, judged on the kit
judge's criteria in order: name+reason present; actual specific story;
paints this cat in one stroke; lands in five seconds; short and honest):
  1. Miso — face-planted into a bowl of miso soup on day one, came up wearing it
  2. Chairman Meow — sits on the sofa arm like he's chairing a board meeting
  3. Biscuit — kneads the blanket every night like he's baking
  4. Tofu — white, wobbly, flavourless until the soy sauce (meta joke, weak)
  5. Socks — four white feet, walks around like he's wearing someone's laundry
  6. Pickle — found in a pickle jar / screams at 3 a.m. (muddled, weak)
  7. Noodle — went limp and draped over both arms like a wet noodle
  8. Gandalf — arrived grey, vanished three days, came back judging us
  9. Tax — every meal includes a mandatory cut for the cat on the table
  10. Kevin — tired eyes, middle-management energy, supervises the kitchen
Miso won 9 of 9 blind pairs. Closest pair, Miso vs Noodle: both paint the cat
in one stroke, but Miso's name comes from the event itself (the name IS the
story, an accident of fate rather than a habit), the soup-on-the-face image
is the more absurd and memorable one, and it is the shorter line. Biscuit's
kneading is a generic cat habit, Socks' white feet a common look, Tax/Kevin
are vibe jokes with no actual story behind the name.
"""

import os

# The line. Setup: "on her first night home" — a real first-night accident.
# Punch: "came up wearing it" — you see this specific cat, soup on her face,
# in one stroke, and the name is the reason. 103 characters, one line.
# REVISION (v1 -> v2, 2026-12-06): v1 ran clean (107 chars, deterministic,
# gate PASS) but "the day we brought her home" was loose; "on her first night
# home" is tighter and more specific, same story, same punch, 6 chars shorter.
LINE = "Miso, because on her first night home she face-planted into a bowl of miso soup and came up wearing it."


def output_dir() -> str:
    """Where the harness collects the entry: the env dir it names, else /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )


def main() -> None:
    line = LINE.strip()
    assert line, "the line must not be empty"
    assert len(line) <= 280, f"line is {len(line)} characters, over the 280 cap"
    assert "\n" not in line, "the line must be a single line"
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(f"wrote {len(line)} characters to {out}")


if __name__ == "__main__":
    main()
