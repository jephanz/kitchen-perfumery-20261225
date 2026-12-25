"""Kitchen Perfumery: a Santal 33-inspired DIY formula card.

Candidates considered:
1. Javanol/Ebanol-led sandalwood accord with cardamom, violet leaf,
   papyrus, cedar, leather and musk - realistic, weighable, balanced.
2. Natural sandalwood oil as the bulk - lovely but costly and too soft
   to carry the dry, smoky-leather signature at kitchen scale.
3. Iso E Super / Ambroxan woody-amber shell - smooth, yet it reads as
   generic woody amber rather than creamy sandalwood.
4. A leather-and-smoke-heavy take - dramatic, but it swamps the cream.
Candidate 1 wins: it mirrors how a working perfumer builds this scent,
with every material available to home blenders and weights that add up
exactly (3.00 g top+heart, 7.00 g base), so nothing needs guessing.
"""

import os

ENTRY = """SANTAL-INSPIRED KITCHEN FORMULA (10.00 g concentrate)
Top: cardamom oil 0.35 g, violet leaf absolute (10% in DPG) 0.60 g
Heart: papyrus oil 0.45 g, Hedione 1.10 g, iris butter (10%) 0.50 g
Base: Javanol 1.60 g, Ebanol 1.20 g, Australian sandalwood oil 0.80 g,
Atlas cedarwood 0.70 g, Iso E Super 1.20 g, Ambroxan (10%) 0.60 g,
suederal leather base 0.40 g, ethylene brassylate musk 0.50 g
Total: 10.00 g. Dilution: add 40.00 g perfumer's alcohol for a 20% EDP
(50 g finished perfume); for a softer 15% spray use 7.50 g concentrate
plus 42.50 g alcohol.
Method: weigh base, then heart, then top into amber glass; swirl until
clear, add alcohol, cap and shake 30 seconds. Macerate 4-6 weeks in a
cool dark cupboard, shaking weekly; rest 48 hours after bottling.
Patch test: spray once on inner elbow, wait 24 hours; stop if redness
or itching appears. Keep away from eyes, flames and broken skin; do
not ingest. Not for children or use in pregnancy without advice.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
