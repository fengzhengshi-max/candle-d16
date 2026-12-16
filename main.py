import os

# Draft 2 (final): each public note gets a role and a weighed share of the
# fragrance, so the blend reads mahogany-first with lavender as a lift.
RECIPE = """Mahogany Teakwood-Inspired Kitchen Candle
An original inspired-by blend from the public notes only.

One 240 ml jar (75 mm wide), 216 g total.
- Wax: 200 g soy-coconut container wax
- Fragrance, 16 g (8% load): rich mahogany oil 6 g, black teakwood oil 5 g, dark oak oil 3 g, frosted lavender oil 2 g
- Wick: 1x ECO-10 cotton wick, sized for a 75 mm jar

Mahogany leads; teakwood and oak give the dry dark-wood body; the small lavender share adds a cool lift, not florals.

1. Stick the wick to the jar centre; hold it upright with a peg.
2. Melt wax in a jug in simmering water to 70C, never over direct flame.
3. Off heat at 65C, add all 16 g fragrance; stir gently 2 minutes.
4. Cool to 55C, pour slowly down the jar side, tap out bubbles, leave 24 hours.
5. Cure 7-10 days before first burn so the woods settle.

Safety: trim wick to 5 mm, burn on a heatproof surface away from drafts, children and pets, never unattended or over 4 hours, and stop at 1 cm of wax left.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
