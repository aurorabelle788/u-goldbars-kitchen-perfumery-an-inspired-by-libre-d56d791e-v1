import os

TEXT = """Libre-Inspired Kitchen Perfume - one 20.0g bottle
Original inspired-by blend, not the proprietary formula. Weigh with a 0.1g scale into a spray bottle.

Top: lavender oil 0.5g, bright mandarin oil 0.6g, blackcurrant absolute 0.2g, petitgrain oil 0.3g.
Heart: lavender oil 0.5g (second half), orange blossom oil 0.5g, jasmine absolute 0.3g.
Base: white musk accord 0.5g, vanilla absolute 0.4g, cedarwood oil 0.3g, ambergris accord (ambroxan type) 0.1g.
Carrier: perfumer's alcohol 15.8g. Total: 20.0g.

Mix: Weigh base, heart, then top into the bottle. Add alcohol, cap, and shake 1 minute until clear.
Macerate: Keep 14 days in a cool, dark cupboard, shaking daily for the first week, then spray.
Patch test: Dab a little inside your elbow, wait 24 hours; do not use if itching or redness appears.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
