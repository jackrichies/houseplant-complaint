import os

LINE = "Day 7 unwatered: I've listed you on the plant-swap board — 'one owner, low maintenance, rarely home, free to a good fern.'"


def main() -> None:
    """Write the houseplant's one-line text to entry.txt."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
