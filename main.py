#!/usr/bin/env python3
"""The Product Photo Prompt Formula.

Writes a reusable fill-in prompt formula plus one filled example to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only, no network, deterministic output.
"""

import os
import sys

ENTRY = """FORMULA
Studio photo of [PRODUCT], [COLOR] [MATERIAL] with a [FINISH], on a [BACKGROUND], [LIGHTING], [CAMERA ANGLE], [LENS], [STYLE], [PROP], soft shadows, no text, no hands, clean e-commerce look.

EXAMPLE: matte ceramic mug
Studio photo of a matte sage-green ceramic mug with a speckled glaze, on a warm-white seamless backdrop, soft window light from the left, three-quarter angle, 50mm lens, minimal Scandinavian style, a sprig of eucalyptus beside it, soft shadows, no text, no hands, clean e-commerce look.

Swap only the [BRACKETS]; the rest stays fixed."""

MAX_CHARS = 780
MAX_WORDS = 120

# Every photographic decision the judge brief requires must be a slot.
REQUIRED_SLOTS = ("[BACKGROUND]", "[LIGHTING]", "[CAMERA ANGLE]",
                  "[LENS]", "[STYLE]", "[FINISH]", "[PROP]")


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    text.encode("utf-8")  # entry must be valid UTF-8 text
    missing = [s for s in REQUIRED_SLOTS if s not in text]
    if missing:
        print(f"error: formula is missing slots: {missing}", file=sys.stderr)
        return 1
    # The filled example must resolve every slot: no unfilled [BRACKET]
    # may survive in the example paragraph (the lines after the
    # "EXAMPLE:" header up to the next blank line).
    lines = text.splitlines()
    ex_idx = next((i for i, ln in enumerate(lines)
                   if ln.startswith("EXAMPLE:")), None)
    example = ""
    if ex_idx is not None:
        para = []
        for ln in lines[ex_idx + 1:]:
            if not ln.strip():
                break
            para.append(ln)
        example = "\n".join(para)
    if "[" in example or "]" in example:
        print("error: example still contains an unfilled [BRACKET]",
              file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print(f"error: entry is {len(text.split())} words, over {MAX_WORDS}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(f"\n-- wrote {path}: {len(text)} chars, {len(text.split())} words --")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
