"""Second Sunrise: a 10 ml DIY perfume recipe inspired by Coco Mademoiselle.

Writes one recipe (<=800 chars) to /output/entry.txt. Original blend from
the public notes; not the commercial formula.
"""
import os

RECIPE = """Second Sunrise — 10 ml inspired-by spray (not Chanel's formula)
Need: 10 ml spray bottle, pipette, 8 ml perfumer's alcohol, skin-safe oils below.
Base first: patchouli 5 drops, vetiver 2, vanilla 4, white musk 3. Heart: May rose 7, jasmine 5, lychee fragrance oil 4 (never juice). Top, half now: Sicilian/sweet orange 3, bergamot FCF 2. Add alcohol, cap, shake 30 seconds. Stand 10 minutes in warm—not hot—tap water, cool, add remaining orange 3 + bergamot FCF 2: this second sunrise keeps citrus bright over the rose-patchouli heart. Rest 48 hours dark, shaking daily; wearable then, best in a week. Label name/date. Patch-test inner elbow 24 hours; obey each supplier's skin limit; keep from eyes/flames. Too earthy? +2 lychee next batch. Too sweet? +1 bergamot."""


NOTES = ("orange", "bergamot", "May rose", "jasmine", "lychee",
         "patchouli", "vetiver", "vanilla", "white musk")
DROPS = {"patchouli": 5, "vetiver": 2, "vanilla": 4, "white musk": 3,
         "May rose": 7, "jasmine": 5, "lychee": 4, "orange": 6, "bergamot": 4}


def check(text):
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    for note in NOTES:
        assert note in text, note
    assert sum(DROPS.values()) == 40  # ~2 ml oils + 8 ml alcohol = ~20%
    for word in ("48 hours", "Patch-test", "Label", "second sunrise"):
        assert word in text, word


def main():
    check(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == RECIPE
    check(written)
    print("entry.txt: %d chars, %d bytes" % (len(written), len(written.encode())))


if __name__ == "__main__":
    main()
