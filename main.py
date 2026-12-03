"""One-Line Office Joke Laugh-Off — make.fun entry.

Writes one joke about office life, a single line, to /output/entry.txt.

Run:
    python3 main.py

The grader runs this program in a sandbox (Python 3.13, no network,
60 seconds per run, two runs) and reads /output/entry.txt. The file
holds exactly one line — 82 characters, no trailing newline — which
the sealed gate scorer checks is UTF-8 text of 1 to 200 characters.
"""

from pathlib import Path

# ENTRY, chosen by Hendra on 3 Dec 2026: "The Wi-Fi went down for ten minutes and three people remembered they had families." — 82 characters.
# Other candidates (all one line, <=200 chars):
#   "I asked for a raise and got a pizza party, so now my salary is measured in slices."  (82 characters)
#   "My boss says we're a family, so I asked who the favourite child is and HR opened a case file."  (93 characters)
#   "The lift has been broken for a month, so the stairs are the only promotion anyone gets here."  (92 characters)
#   "HR told me to bring my whole self to work, so I brought the one that updates its resume at lunch."  (97 characters)
ENTRY = "The Wi-Fi went down for ten minutes and three people remembered they had families."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
