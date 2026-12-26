"""Write the one-line pancake recipe to /output/entry.txt."""

import os

# Final line, revised after the first run: the trick is now explained where
# it happens (baking powder last, so its lift hits the pan instead of
# escaping during the rest) and the flip cue gains the set edges, keeping
# the cooking order exact and the sentence under the 200-character gate.
LINE = (
    "Whisk 120g flour, 1 tbsp sugar, ½ tsp salt into 180ml buttermilk "
    "+ 1 egg (2:3); rest 10 min, add 2 tsp baking powder last so lift "
    "hits pan, fry in butter on medium, flip when bubbles pop, edges set."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
