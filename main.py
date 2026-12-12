"""The 3-Ingredient Home Recipe That Tastes Expensive. Writes one entry line to /output/entry.txt."""
import os
LINE = 'Eggs, butter, sourdough: fry the eggs in foaming browned butter, pile onto buttered sourdough, finish with flaky salt — tastes like a $28 brunch plate.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
