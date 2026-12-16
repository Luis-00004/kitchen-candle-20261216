"""Kitchen Candle: an original inspired-by mahogany teakwood recipe.

Mechanism: staged fragrance addition — the 14 g of woods (mahogany,
teakwood, oak) go in at 68°C, then the 2 g of frosted lavender is added
last at 60°C so its delicate frosted top note is not cooked off. A
reserve of about 20 g is held back at pouring and rewarmed to top up
the sinkhole that forms around the wick as the candle cools. The
amounts add up: 200 g wax + 16 g fragrance (8% load) = 216 g total,
which fits the 300 ml heat-safe jar.
"""

import os

ENTRY = """Two-Stage Mahogany Teakwood — an original inspired-by blend from the public notes only, not the proprietary formula.
Weigh: 200 g soy-coconut wax; fragrance 16 g (8% load): rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. Vessel: 300 ml jar, 82 mm wide; CD-16 cotton wick, centred and taut.
Melt wax to 75°C in a double boiler. Off heat, cool to 68°C and stir in the 14 g of woods for 1 minute; cool to 60°C, add the 2 g lavender last so its frosted top note is not cooked off, stir 30 seconds. Pour at 57°C, holding back about 20 g; after 30 minutes poke two relief holes beside the wick, rewarm the reserve to 60°C and top up the sinkhole. Cool undisturbed 24 hours; cure 10 days before first burn.
Burn safety: trim the wick to 5 mm before every burn, burn at most 3 hours until the melt pool nears the edge, keep away from the stove, drafts and anything flammable, never leave unattended, and stop when 10 mm of wax remains."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    output = os.environ.get("OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
