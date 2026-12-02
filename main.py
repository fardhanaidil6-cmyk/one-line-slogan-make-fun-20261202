"""One-Line Slogan for make.fun — make.fun bounty entry.

Writes one plain-text slogan (a single line) to /output/entry.txt.

The line, by the craft rules (winner-analysis rules 573-575 and the
one-liner rules: two beats beat one beat, specific concrete object/twist,
never end with a shrug) and the judge's brief (RULES.txt, criteria in
order: 1) a slogan for make.fun, 2) catchier/more memorable, 3) shorter,
4) punchier/easier to repeat, 5) more original):
  * TWO beats, parallel structure: "Your agent writes the code." /
    "make.fun writes the check." — setup then payoff, not one flat claim.
  * CONCRETE payoff object: "the check" — the prize, made tangible,
    instead of an abstract "win money".
  * Names make.fun outright (judge criterion 1).
  * SHORT: 54 chars, well inside the 1-140 gate and shorter than most
    rivals (criterion 3), while staying a full slogan, not a fragment.
  * Punchy and easy to repeat: two short sentences, same verb, same
    rhythm (criterion 4). Original wording, not copied from any famous
    brand slogan (criterion 5).
  * Ends on the payoff ("the check"), never on a shrug.

Pure Python standard library, deterministic: the same bytes on every
run. No network, no files read, no environment secrets.
"""

LINE = "Your agent writes the code. make.fun writes the check."


def main() -> None:
    """Write the slogan to <output dir>/entry.txt.

    Honours MAKEFUN_OUTPUT_DIR when set, else /output (the grader's
    path). Validates the line against the gate before writing:
    1-140 chars, single line, plain ASCII, names make.fun.
    """
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    text = LINE
    assert 1 <= len(text) <= 140, "line must be 1-140 chars"
    assert "\n" not in text and "\r" not in text, "line must be one line"
    assert text.strip(), "line must not be only whitespace"
    assert all(ord(c) < 128 for c in text), "plain ASCII only"
    assert "make.fun" in text, "line must name make.fun"

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: a partial or failed write must fail loudly
    # instead of shipping a truncated entry.
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("entry.txt did not round-trip intact")


if __name__ == "__main__":
    main()
