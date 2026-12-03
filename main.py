"""A drama queen houseplant speaks."""

import os


def main() -> None:
    entry = "Day 31. When the police ask, tell them I died of natural causes. The natural cause was you."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
