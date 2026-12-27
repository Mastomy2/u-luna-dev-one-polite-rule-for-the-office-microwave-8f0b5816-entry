"""One polite rule for the shared office microwave."""

import os

RULE = (
    "Dearest colleague, please stay with your popcorn: one extra minute "
    "turns snack time into a floor-wide fire drill, lightly buttered."
)

assert 1 <= len(RULE) <= 160


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RULE)


if __name__ == "__main__":
    main()
