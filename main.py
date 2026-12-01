"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

Writes a single short pitch (no trailing newline) for a 1 kg
high-protein pizza recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when unset). Stdlib only.

Protein math (honest, per 1 kg pizza):
  250g grilled chicken breast ~78g + 150g low-fat mozzarella ~28g
  + 150g Greek yogurt ~15g + 200g flour ~20g + 1 egg ~6g
  = ~147g total, claimed conservatively as 145g.
"""

import os

PITCH = (
    "One kilo, 145g of protein, zero compromise: a Greek-yogurt dough \u2014 "
    "200g flour, 150g yogurt, one egg \u2014 bakes crisp and golden at 220\u00b0C "
    "in a home oven. Smother it in rich tomato sauce, 250g of smoky grilled "
    "chicken, and 150g of low-fat mozzarella that bubbles and browns. Every "
    "slice is juicy, cheesy, and genuinely filling \u2014 a full kilo of pizza "
    "that eats like a cheat meal and fuels like a gym meal. Bake it tonight."
)


def main():
    # Guard: entry must be 1-600 chars, not whitespace-only.
    if not 1 <= len(PITCH) <= 600 or not PITCH.strip():
        raise ValueError("PITCH must be 1-600 non-whitespace characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
