"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to entry.txt and prints it.
Deterministic, standard library only, plain ASCII.
"""

import os

ENTRY = (
    "One-Pound Banana Cake. "
    "1 lb (450 g) plain flour, 1 lb (450 g) butter, 1 lb (450 g) sugar, "
    "1 lb (450 g) eggs (about 8), 1 lb (450 g) very ripe bananas, mashed. "
    "Cream butter and sugar until pale, 4 minutes. "
    "Beat in eggs one at a time, then fold in mashed bananas. "
    "Fold in flour in two batches with 2 tsp baking powder and a pinch of salt. "
    "Pour into a greased 23 cm round tin. "
    "Bake at 180C (350F) for 55-60 minutes until a skewer comes out clean. "
    "Cool 10 minutes in the tin. "
    "Variations: fold in 100 g dark chocolate chips; "
    "or swap 50 g flour for cocoa and add a spoon of coffee. "
    "Tips: (1) Use bananas black-spotted - the riper, the moister the crumb. "
    "(2) Don't overmix once the flour goes in, or the cake won't rise evenly. "
    "(3) Brush the warm cake with a little honey to lock in banana flavour."
)


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry must be 1-1000 characters, got {len(ENTRY)}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
