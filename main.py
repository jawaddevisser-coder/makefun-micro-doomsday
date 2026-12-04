"""Entrypoint for the make.fun micro entry: The End Is Nigh: Funniest Doomsday Prediction.

Writes the entry text to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os

# The entry text, exactly as submitted (one trailing newline added on write).
# Output directory comes from MAKEFUN_OUTPUT_DIR (default: out).
CONTENT = """Tuesday, 14 February 2034: the world ends when every printer on Earth runs out of ink at once during Valentine's card season, and humanity simply gives up."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONTENT)
        f.write("\n")

if __name__ == "__main__":
    main()
