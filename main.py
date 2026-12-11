"""Sauvage-inspired DIY recipe entry (weighed formula, 20.00g EDP)."""

ENTRY = """Sauvage-inspired DIY (not the commercial formula) — weighed EDP, 20.00g, 15% concentrate. Use a 0.01g scale, glass, gloves.
Concentrate 3.00g: Ambrox Super 1.05g, Hedione 0.55g, bergamot FCF 0.60g, lavender oil 0.36g, Sichuan pepper oil 0.12g, star anise oil 0.04g, vanillin 0.06g, elemi oil 0.12g, vetiver oil 0.10g. Perfumer's alcohol 96%: 17.00g.
Notes: top bergamot; heart Sichuan pepper, lavender, star anise; base ambroxan, vanilla (vanillin), elemi, vetiver.
Order: dissolve vanillin in Hedione (gentle warm bath); add Ambrox Super, elemi, vetiver; then lavender, star anise, Sichuan pepper; bergamot last. Rest concentrate 48h dark, add alcohol, seal.
Macerate 21 days cool and dark, shake daily in week 1; test on strips days 7/14/21. Chill 24h, paper-filter into amber spray.
Safety: patch test 24h, stop if irritation; never ingest or use near eyes; alcohol is flammable — no flame/heat, ventilate well; store sealed, cool, dark, away from children and pets."""


import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
