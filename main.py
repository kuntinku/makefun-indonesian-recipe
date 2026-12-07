#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe — make.fun entry.

Writes one concrete Indonesian recipe to /output/entry.txt: Rendang
Daging Sapi — beef slow-braised in spiced coconut milk until dark,
glossy and fork-tender. Ingredients with amounts, clear steps, timings
and doneness cues a first-time home cook can follow.
"""

import os

ENTRY = (
    "RENDANG DAGING SAPI \u2014 beef slow-braised in spiced coconut milk until "
    "dark, glossy and fork-tender. Serves 4.\n"
    "\n"
    "Ingredients: 1 kg beef chuck, cubed; 400 ml coconut milk; 2 stalks "
    "lemongrass, bruised; 3 kaffir lime leaves; 2 cm galangal, sliced; "
    "1 cinnamon stick; 2 star anise; salt. Spice paste: 8 shallots, "
    "5 garlic cloves, 3 red chillies, 2 cm ginger, 2 cm turmeric, "
    "1 tsp coriander seeds.\n"
    "\n"
    "Blend the paste smooth and fry in 2 tbsp oil over medium heat for "
    "5 minutes until fragrant. Add the beef, lemongrass, galangal, lime "
    "leaves, cinnamon and star anise; stir 5 minutes to coat. Pour in "
    "the coconut milk and bring to a gentle simmer. Cook on low heat "
    "2.5-3 hours, stirring every 15 minutes, until the sauce thickens, "
    "darkens and the oil splits. The beef should be caramel-brown, "
    "meltingly tender, scented with lemongrass and lime leaf. Rest "
    "10 minutes and serve with warm rice."
)

# The competition gates entry.txt at 1-1000 characters (text + newline).
# Enforced here so an over-long recipe fails loudly at build time,
# not silently on the server.
MAX_CHARS = 1000


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
