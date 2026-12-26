"""A short DIY perfume recipe inspired by Black Opium's public notes."""
from pathlib import Path

RECIPE = """Midnight Kitchen (10 g batch, inspired-by, not a copy)
Weigh into a dark glass bottle: perfumer's alcohol 7.80 g, vanilla
extract (10% in alcohol) 0.80 g, coffee absolute or strong cold-brew
tincture 0.45 g, jasmine absolute 0.25 g, orange blossom absolute
0.20 g, pear accord or pear ester 0.15 g, pink pepper oil 0.08 g,
patchouli oil 0.17 g, cedarwood oil 0.10 g.
Mix in order: dissolve the absolutes and oils in the alcohol, add
vanilla then coffee last so the coffee stays dark against the sweet
base, cap and shake 30 seconds. Macerate 3 weeks in a cool dark
cupboard, shaking daily the first week; cure 1 more week after
filtering through a coffee filter into a spray bottle. Rest 48 hours
before first wear. Safety: patch-test on the inner elbow for 24
hours, keep off broken skin and eyes, stop if it itches, and never
use undiluted absolutes on skin. The bitter coffee leads,
vanilla rounds it, jasmine and orange blossom lift the heart, and
patchouli with cedar leaves a dry woody trail.
"""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
