"""Write the smart fridge's 2 AM group-chat message to entry.txt.

Candidates considered (scored on premise, punchline timing,
2 AM specificity, originality, clean natural wording):
- inspected the cheese, saluted the pickles, one grape, no explanation
- standing in my light like sunrise, leftovers updating their terms
- read the yogurt date like a contract, chose the exact spoonful
Winner below: fourth opening and 2 AM land in the first words,
barefoot cold noodles strand by strand is the specific detail,
and the tiny interrogation room punchline lands last.
"""

import os
from pathlib import Path

ENTRY = (
    "Fourth 2 AM opening: barefoot, he's eating cold noodles "
    "strand by strand in my light like I'm a tiny interrogation room."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
