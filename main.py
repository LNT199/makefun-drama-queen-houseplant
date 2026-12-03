"""Drama Queen Houseplant — one-line complaint from an unwatered houseplant.

The plant's owner shows it to Maya every Sunday and calls it thriving,
but Maya is the one who actually waters it.
"""

import os

# The entry: a single line, spoken by the plant, 99 characters.
ENTRY = "You show me to Maya every Sunday and say I'm thriving. You haven't watered me in 31 days. Maya has."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
