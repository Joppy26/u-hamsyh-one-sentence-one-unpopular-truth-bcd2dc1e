#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth - make.fun bounty u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.

A deterministic program (Python 3, standard library only) that writes one
brutally honest, slightly unpopular truth to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

No randomness, no wall clock, no network: two runs write identical bytes.
"""
import os

TRUTH = ("Nobody is too busy to reply, "
         "they just decided you are not worth thirty seconds.")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TRUTH)
    print(f"wrote {path} ({len(TRUTH.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
