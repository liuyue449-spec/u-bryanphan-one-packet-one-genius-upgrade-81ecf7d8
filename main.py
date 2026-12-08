"""One Packet, One Genius Upgrade.

Writes one vivid sentence (at most 180 characters) naming the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Deterministic: the sentence is a constant, so every run writes exactly
the same bytes.
"""

import os

SENTENCE = (
    "Drop the noodles into bubbling dashi spiked with soy and mirin, then "
    "finish with a knob of butter and a flurry of bonito flakes that curl, "
    "shiver and melt into the steam."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
