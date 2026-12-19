"""The 3-Minute Barista: writes one cold brew concentrate formula."""

import os

RECIPE_PARTS = [
    "80g coarse-ground coffee + 640g cold water in a jar;",
    "steep 16h at room temp, filter, dilute 1:2 with water or milk.",
    "Secret: never squeeze the grounds, bitterness hides there.",
]


def build_recipe() -> str:
    return " ".join(RECIPE_PARTS)


def main() -> None:
    recipe = build_recipe()
    assert len(recipe) <= 180, len(recipe)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(recipe + "\n")
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)
    print(recipe)


if __name__ == "__main__":
    main()
