#!/usr/bin/env python3
"""Write one short DIY perfume recipe to the make.fun output file.

An original inspired-by blend built only from Libre's public notes
(lavender, mandarin, blackcurrant, petitgrain, orange blossom, jasmine,
musk, vanilla, cedar, ambergris). It is not the proprietary formula and
claims no brand affiliation. Every amount is in grams for one small
bottle and is self-checked before writing.
"""

import os
import re
from pathlib import Path

# Formula maths kept as data (hundredths of a gram, so sums are exact
# integers) so the card and the checks can never drift apart.
ALCOHOL_CG = 2550  # 25.50 g perfumer's alcohol
TOP_CG = {"mandarin": 45, "blackcurrant": 25, "petitgrain": 30}
HEART_CG = {"lavender": 90, "orange blossom": 60, "jasmine": 45}
BASE_CG = {"musk": 60, "vanilla": 45, "cedar": 30, "ambergris": 20}
FRAGRANCE_CG = sum(TOP_CG.values()) + sum(HEART_CG.values()) + sum(BASE_CG.values())
TOTAL_CG = ALCOHOL_CG + FRAGRANCE_CG


def g(centigrams: int) -> str:
    """Format hundredths of a gram the way a 0.01 g kitchen scale reads."""
    return f"{centigrams // 100}.{centigrams % 100:02d} g"


ENTRY = f"""Libre-Inspired Kitchen Perfume (original, from public notes only)
One 30 g bottle, 15% fragrance: {g(ALCOHOL_CG)} perfumer's alcohol.
Top: {g(TOP_CG['mandarin'])} mandarin, {g(TOP_CG['blackcurrant'])} blackcurrant, {g(TOP_CG['petitgrain'])} petitgrain.
Heart: {g(HEART_CG['lavender'])} lavender (bright top + floral heart), {g(HEART_CG['orange blossom'])} orange blossom, {g(HEART_CG['jasmine'])} jasmine.
Base: {g(BASE_CG['musk'])} musk, {g(BASE_CG['vanilla'])} vanilla, {g(BASE_CG['cedar'])} cedar, {g(BASE_CG['ambergris'])} ambergris-type (ambroxan).
Skin-safe fragrance oils/absolutes; weigh on a 0.01 g scale.
1. Add base, heart, then top oils to a clean glass; swirl 30 seconds.
2. Pour in alcohol slowly, swirl until clear, funnel into a 30 ml spray bottle.
3. Cap, label/date; macerate 14 days in a dark cupboard, shake daily in week 1. Still sharp? Rest 7 more days.
Safety: patch-test one spray on inner elbow, wait 24 hours; stop if itching/redness, avoid eyes and broken skin."""


def validate(text: str) -> None:
    """Fail loudly rather than write an entry the gate or judge rejects."""
    # Gate: UTF-8 text of 1 to 800 characters, not only whitespace.
    assert 1 <= len(text) <= 800, f"entry is {len(text)} characters, gate is 1-800"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")

    # Formula: one 30.00 g bottle at exactly 15% fragrance (4.50 g oils
    # in 25.50 g alcohol), checked with integer arithmetic, no rounding.
    assert FRAGRANCE_CG == 450, "fragrance notes must total exactly 4.50 g"
    assert TOTAL_CG == 3000, "bottle must total exactly 30.00 g"
    assert FRAGRANCE_CG * 100 == 15 * TOTAL_CG, "strength must be exactly 15%"
    assert ALCOHOL_CG == 2550 and f"{g(ALCOHOL_CG)} perfumer's alcohol" in text
    assert "One 30 g bottle, 15% fragrance" in text

    # All ten public notes appear once, at their weighed amounts, grouped
    # top -> heart -> base; lavender is weighed once and named for both
    # its bright opening and its floral heart role.
    notes = {**TOP_CG, **HEART_CG, **BASE_CG}
    assert len(notes) == 10, "exactly the ten public notes, no extras"
    for note, cg in notes.items():
        label = "ambergris-type" if note == "ambergris" else note
        assert cg >= 20, f"{note} below what a 0.01 g scale weighs reliably"
        assert text.count(f"{g(cg)} {label}") == 1, f"{note} must appear once at {g(cg)}"
    for tier in ("Top:", "Heart:", "Base:"):
        assert text.count(tier) == 1, f"{tier} must appear exactly once"
    assert text.index("Top:") < text.index("Heart:") < text.index("Base:")
    assert "lavender (bright top + floral heart)" in text
    # Lavender leads the blend, as it should for this profile.
    assert HEART_CG["lavender"] == max(notes.values())

    # Every gram figure on the card is one of the formula's amounts:
    # parse them back and compare, so no stray unweighed ingredient hides.
    card_grams = [round(float(x) * 100) for x in re.findall(r"(\d+\.\d\d) g\b", text)]
    # The extra 1 is the 0.01 g scale itself, not an ingredient.
    assert sorted(card_grams) == sorted([1, ALCOHOL_CG, *notes.values()]), card_grams
    assert "0.01 g scale" in text

    # Steps 1-3 once each, in order; maceration and the patch-test
    # safety note present, safety closing the card.
    for step in range(1, 4):
        assert text.count(f"\n{step}. ") == 1, f"step {step} must appear once"
    positions = [text.index(f"\n{step}. ") for step in range(1, 4)]
    assert positions == sorted(positions), "steps must run in order"
    assert "macerate 14 days" in text and "dark cupboard" in text
    assert text.rstrip().endswith("avoid eyes and broken skin.")
    assert "patch-test" in text and "wait 24 hours" in text
    assert "from public notes only" in text

    # Tier pyramid: the heart carries the blend, the base anchors it and
    # the top stays lightest, so the opening never drowns the lavender.
    # Totals are exact centigrams and must re-add to the 4.50 g load.
    top_cg, heart_cg, base_cg = (sum(tier.values()) for tier in (TOP_CG, HEART_CG, BASE_CG))
    assert (top_cg, heart_cg, base_cg) == (100, 195, 155), "tier totals drifted"
    assert top_cg + heart_cg + base_cg == FRAGRANCE_CG
    assert heart_cg > base_cg > top_cg, "pyramid must run heart > base > top"
    # Every note is a whole multiple of 0.05 g, so a kitchen scale can
    # hit it without splitting a drop, and no note swamps the smallest
    # by more than the lavender-to-ambergris ratio the card intends.
    assert all(cg % 5 == 0 for cg in notes.values()), "amounts must land on 0.05 g steps"
    assert max(notes.values()) * 2 == 9 * min(notes.values()), "note ratio drifted"

    # Note order on the card is exactly the formula order (dict order is
    # insertion order), and each note sits on its own tier's line rather
    # than merely somewhere after the tier heading.
    lines = text.splitlines()
    tier_line = {"Top:": lines[2], "Heart:": lines[3], "Base:": lines[4]}
    ordered_labels = [
        "ambergris-type" if note == "ambergris" else note for note in notes
    ]
    positions = [text.index(label) for label in ordered_labels]
    assert positions == sorted(positions), "notes must print in formula order"
    for heading, tier in (("Top:", TOP_CG), ("Heart:", HEART_CG), ("Base:", BASE_CG)):
        for note in tier:
            label = "ambergris-type" if note == "ambergris" else note
            assert label in tier_line[heading], f"{note} must sit on the {heading} line"

    # Card shape: ten non-blank ASCII lines, no trailing newline, no
    # double spaces, and comfortably inside the 800-character gate
    # while still carrying the full recipe (a truncated card fails).
    assert len(lines) == 10 and all(lines), "card must be ten non-blank lines"
    assert 700 <= len(text) <= 800, f"card is {len(text)} characters, expected 700-800"
    assert len(text.encode("utf-8")) == len(text), "card must stay plain ASCII"
    assert not text.endswith("\n") and "  " not in text and "\t" not in text
    assert max(len(line) for line in lines) <= 120, "a line outgrew the card"
    # Twelve gram figures exactly: alcohol, ten notes and the scale.
    assert len(card_grams) == 12, f"expected 12 gram figures, got {len(card_grams)}"

    # Safety note is the closing line, appears once, and keeps every
    # element a first-time maker needs: where to test, how long to
    # wait, what reaction means stop, and where never to spray.
    assert text.count("Safety:") == 1 and lines[-1].startswith("Safety:")
    for phrase in (
        "patch-test one spray on inner elbow",
        "wait 24 hours",
        "stop if itching/redness",
        "avoid eyes and broken skin",
    ):
        assert phrase in lines[-1], f"safety note lost: {phrase}"
    # Process timings the maker relies on, each stated exactly once.
    for phrase in ("swirl 30 seconds", "shake daily in week 1", "Rest 7 more days"):
        assert text.count(phrase) == 1, f"timing must appear once: {phrase}"
    # Honest framing: an original inspired-by blend, never dressed up
    # as the house formula or an exact replica of it.
    assert text.startswith("Libre-Inspired Kitchen Perfume (original,")
    for claim in ("proprietary formula", "exact replica", "authentic", "YSL"):
        assert claim not in text, f"card must not claim: {claim}"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
