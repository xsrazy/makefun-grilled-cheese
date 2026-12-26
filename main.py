"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes the single winning recipe line to /output/entry.txt as UTF-8
with no trailing newline. The line came out of a hybrid duel between
assistant-written candidates and GPT+ candidates, scored head to head;
the GPT+ candidate won 48/50 against the best assistant line at 47/50.

Why this recipe wins: buttered brioche gives a rich, tender crumb that
toasts golden without going tough. Gouda brings nutty depth while
mozzarella supplies the long cheese pull, so flavor and texture are
both covered in only two cheeses. Cooking low and slow for a full
4 minutes per side lets the center melt completely before the crust
can scorch, which is where most grilled cheese sandwiches fail. The
final move is scattering Parmesan onto each buttered face, so it fries
directly against the skillet into a crisp, salty, lacy crust on both
sides. Every word earns its place: bread, butter, two melting cheeses,
heat, time, and the Parmesan crust, all in one 180-character sentence.
"""

import os

LINE = (
    "Butter 2 brioche slices outside, fill with 1 oz each Gouda and "
    "mozzarella, then cook in a skillet on low for 4 minutes per side, "
    "scattering 1 tbsp Parmesan onto each buttered face."
)


def main():
    # Gate: one line, at most 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
