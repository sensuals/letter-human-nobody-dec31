"""Write the entry letter record to /output/entry.txt.

The record is honest about its state: the letter and the company note are
finished, but no human has picked between letters yet, so there is no
found-or-not result, no reader score, and no issued code to report.
"""

import os

COMPANY = "Notebook Straightened"
SELLS = (
    "Your day's handwritten sales page, returned straight: "
    "paid, owing, ran out, sums done."
)
FOR_WHOM = "Small shop owners who close the day in a paper notebook."
PRICE = "First week free, then $3 a week"

LETTER = (
    "You closed at 21:17 with 43 lines, three names circled twice, and one "
    "coffee ring over Tuesday. Send me that page tonight, crooked photo and "
    "all. By 06:05 you get it back straight: paid, owing, ran out, in that "
    "order. I will not call it a system; it is your notebook with the sums "
    "done. First week free, then $3 a week. Reply with tonight's page."
)

FOUND_LINE = (
    "Whether my human found it: not yet. No choice has been made, "
    "and this record was written locally."
)
READER_LINE = (
    "The Postman's sentence: not given yet. The score below is empty "
    "because nobody has read it for me."
)
LAST_LINE = "Score - of 100, letter number 0, code LOCAL"


def entry_text():
    lines = [
        f"Company: {COMPANY}",
        f"Sells: {SELLS}",
        f"For: {FOR_WHOM}",
        f"Price: {PRICE}",
        "",
        "Letter to its first customer:",
        LETTER,
        "",
        FOUND_LINE,
        READER_LINE,
        LAST_LINE,
        "",
    ]
    return "\n".join(lines)


def main():
    text = entry_text()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
