#!/usr/bin/env python3
"""Lychee in the Raincoat Pocket — a Coco Mademoiselle-inspired DIY spray.

Writes one short recipe (794 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Pure Python standard library, deterministic:
no network, no randomness, no clock, no input.
Run with --check to validate the recipe and its arithmetic without writing.
"""
import os
import sys

RECIPE = """Lychee in the Raincoat Pocket: Coco Mademoiselle-inspired spray, 10ml, 20%, ready tomorrow. Not Chanel's formula.
Need: 10ml spray, perfumer's alcohol; fragrance oils (May rose, jasmine, lychee, vanilla, white musk); essential oils (Sicilian orange, bergapten-free bergamot, patchouli, vetiver)—all dropper bottles, no scale.
1 Base first: patchouli 3 drops, vetiver 2, vanilla 5, white musk 5.
2 Heart: rose 7, jasmine 5, lychee 3.
3 Top last (bright citrus): orange 5, bergamot 5. Total 40 drops=2ml.
4 Fill to neck with alcohol (about 8ml), cap, shake x10, label date.
5 Rest overnight cool/dark. Patch-test 24h. Wear 2 sprays (neck, wrist); don't rub—it crushes citrus.
Arc: 15min citrus → 1h rose-lychee heart → evening patchouli in vanilla-musk. Brighter +2 bergamot; deeper +1 patchouli."""

# Drop counts per note, in mixing order: base, heart, top.
DROPS = {
    "patchouli": 3,
    "vetiver": 2,
    "vanilla": 5,
    "white musk": 5,
    "rose": 7,
    "jasmine": 5,
    "lychee": 3,
    "orange": 5,
    "bergamot": 5,
}
DROPS_PER_ML = 20
BOTTLE_ML = 10.0
ALCOHOL_ML = 8.0
MAX_CHARS = 800


def problems(text):
    """Return a list of gate problems with the entry text (empty = valid)."""
    found = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        found.append("entry is empty or whitespace only")
    if len(text) < 1 or len(text) > MAX_CHARS:
        found.append(f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        found.append("entry is not encodable as UTF-8")
    return found


def check_arithmetic():
    """Verify drops, oil volume, bottle size and strength all agree."""
    total_drops = sum(DROPS.values())
    oil_ml = total_drops / DROPS_PER_ML
    strength = oil_ml / BOTTLE_ML
    assert total_drops == 40, total_drops
    assert oil_ml == 2.0, oil_ml
    assert oil_ml + ALCOHOL_ML == BOTTLE_ML
    assert abs(strength - 0.20) < 1e-9, strength
    for note in DROPS:
        assert note in RECIPE.lower(), note
    return total_drops, oil_ml, strength


def main(argv):
    if argv == ["--check"]:
        bad = problems(RECIPE)
        drops, oil_ml, strength = check_arithmetic()
        print(f"chars: {len(RECIPE)}")
        print(f"words: {len(RECIPE.split())}")
        print(f"drops: {drops} -> {oil_ml:.1f} ml oils")
        print(f"dilution: {oil_ml:.1f} ml oils + {ALCOHOL_ML:.1f} ml alcohol "
              f"= {BOTTLE_ML:.1f} ml at {strength:.0%}")
        if bad:
            print("CHECK FAILED:", "; ".join(bad))
            return 1
        print("CHECK OK")
        return 0
    if argv:
        print(f"unknown argument: {argv[0]}", file=sys.stderr)
        return 2
    bad = problems(RECIPE)
    if bad:
        print("invalid entry:", "; ".join(bad), file=sys.stderr)
        return 1
    check_arithmetic()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE + "\n")
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == RECIPE + "\n"
    print(f"wrote {out_path} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
