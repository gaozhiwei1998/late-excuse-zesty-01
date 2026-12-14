"""Entry for make.fun: The Funniest One-Line Late Excuse.

Writes one sentence to /output/entry.txt (gate: 160 characters).

Why this line: it starts with the most defensive sentence in the
late person's armoury — I left on time — then derails into civic
heroism. A neighbour's escaped dog is specific enough to picture
and noble enough to be unanswerable. The punchline reframes the
whole delay as a calendar problem: heroism runs on its own clock.
One sentence, no grovelling, the excuse as a tiny adventure film.
"""
import os

LINE = "I left on time; then my neighbour's dog escaped, I became the search party, and heroism has no respect for calendars."
# Gate from the competition rules: entry.txt, 1-160 characters.
GATE = 160


def write_entry(line, out_dir):
    """Gate-check the sentence and write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 160-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
