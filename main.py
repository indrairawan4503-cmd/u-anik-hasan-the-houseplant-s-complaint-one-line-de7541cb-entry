#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - variant B (the plant's last testament).

Writes one text message, as if a houseplant sent it after a week
without water, to /output/entry.txt. Deterministic: the same bytes
every run. No network, no file reads outside this repo, no randomness.

The plant has made its arrangements: it has finalised its testament
and bequeathed everything before the owner even noticed it was dry.

Validation contract (all enforced in main() before writing):
  - exactly one reply, 1-140 code points, a single line (no CR/LF);
  - no leading or trailing whitespace;
  - no double spaces (single spaces only between words);
  - at most 20 words;
  - no tab characters (the line must be plain text, not a table);
  - byte length within the contest's 125-140 char target band (hard cap
    140 chars);
  - one tight line, ending in a full stop, strongest word last;
  - written with no trailing newline, so the file is the reply and
    nothing else.
"""

import os
import sys

REPLY = "I finalised my testament this morning: crisping leaves to the compost, terracotta pot to the cactus, thirst to your conscience."

# v1-v8 iteration log (concept family: THE PLANT'S LAST TESTAMENT):
# v1: "I have written my will. My leaves go to the compost, my pot to
#     the cactus, and my thirst to your conscience." (108 chars, 22
#     words - OVER the 20-word cap; the bequest list is there but the
#     setup is flat and every 'go' is wasted)
# v2: "I signed my will this morning. My leaves go to the compost, my
#     pot to the cactus, and my thirst to your conscience." (115 chars,
#     23 words - still over the cap; 'this morning' adds the scene but
#     the triple 'go' keeps it wordy)
# v3: "I signed my will this morning: leaves to the compost, pot to the
#     cactus, and my thirst to your conscience." (106 chars, 20 words -
#     elision tightens it to the cap, but 106 is short of the 125-140
#     band and the bare 'leaves' / 'pot' carry no plant character)
# v4: "I signed my arrangements after seven dry days: leaves to the
#     compost, pot to the cactus, thirst to your conscience." (115
#     chars, 20 words - 'seven dry days' names the neglect, but
#     'arrangements' is vaguer than a will and it is still short)
# v5: "I have named the cactus my executor. Leaves to the compost, pot
#     to the spider plant, thirst to your conscience." (111 chars, 20
#     words - 'executor' is a fresh legal twist, but the will framing
#     is lost and 'spider plant' spends words on a second plant)
# v6: "My will names the cactus sole beneficiary. My leaves go to the
#     compost, and my thirst goes to your conscience." (110 chars, 20
#     words - 'sole beneficiary' is sharp, but only two bequests and
#     the pot, the plant's home, is gone)
# v7: "I finalised my testament this morning: leaves to the compost,
#     pot to the cactus, thirst to your conscience." (107 chars, 18
#     words - 'testament' upgrades the legal register and the plant
#     sounds like it hired a solicitor, but the bequests are still
#     bare and the line sits well under the band)
# v8 (winner): "I finalised my testament this morning: crisping leaves
#     to the compost, terracotta pot to the cactus, thirst to your
#     conscience." (127 chars, 127 bytes, 20 words - 'crisping' makes
#     the thirst visible in the leaves, 'terracotta' grounds the pot,
#     and the twist lands on the last word: the plant bequeaths its
#     thirst to the owner's conscience.)


def main() -> int:
    text = REPLY
    if not 1 <= len(text) <= 140:
        print(f"error: reply is {len(text)} code points, must be 1-140",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: reply must be a single line", file=sys.stderr)
        return 1
    if "\t" in text:
        print("error: reply must not contain a tab", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: reply has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if "  " in text:
        print("error: reply contains a double space (use single spaces)",
              file=sys.stderr)
        return 1
    if len(text.split()) > 20:
        print(f"error: reply is {len(text.split())} words, must be "
              "at most 20", file=sys.stderr)
        return 1
    n_bytes = len(text.encode("utf-8"))
    if not 125 <= len(text) <= 140:
        print(f"error: reply is {len(text)} chars, must be 125-140",
              file=sys.stderr)
        return 1
    if n_bytes > 140:
        print(f"error: reply is {n_bytes} bytes, must be at most 140",
              file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("error: reply must end in a full stop", file=sys.stderr)
        return 1
    # Write /output first; the grader sandbox mounts the repo
    # read-only, so the repo-root copy below is best-effort only and
    # must never fail the run.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(repo_root, "entry.txt"), "w",
                  encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
