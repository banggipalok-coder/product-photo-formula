#!/usr/bin/env python3
"""Validator and exporter for the product-photo prompt formula entry.

Writes the entry text to an output directory chosen from the
MAKEFUN_OUTPUT_DIR environment variable, a command-line argument,
/output when present, or a local output folder resolved to an
absolute path. The committed entry.txt next to this script is only
read back for comparison, never written by this script.
"""

import os
import stat
import sys
from pathlib import Path

ENTRY_TEXT = """FORMULA: Studio photo of [PRODUCT + material/color/size], [LIGHTING: 60cm softbox left 45deg, reflector right, no flash], [BACKGROUND: seamless matte #F7F3EC sweep], [CAMERA ANGLE: 30deg high three-quarter, centered, 15% margin], [LENS: 85mm f/8, focus front label], [SHADOW/PROPS: soft contact shadow; none or 1 scale coin], [STYLE: e-commerce hero, true color, square crop]. Negative: blur, glare, warped logo, extra objects, text.
EXAMPLE: Studio photo of 350ml matte sage ceramic mug, speckled glaze, cream interior, C-handle left, 60cm softbox left 45deg, reflector right, no flash, seamless matte #F7F3EC sweep, 30deg high three-quarter, centered, 15% margin, 85mm f/8, focus front label, soft contact shadow, no props, e-commerce hero, true color, square crop. Negative: blur, glare, warped logo, extra objects, text."""

# Each template slot label must appear verbatim in the FORMULA section.
TEMPLATE_SLOTS = (
    "[product",
    "[lighting:",
    "[background:",
    "[camera angle:",
    "[lens:",
    "[shadow/props:",
    "[style:",
)

# The EXAMPLE must visibly fill every slot with the same decisions.
EXAMPLE_FILLS = {
    "product": ("350ml", "ceramic mug", "sage"),
    "lighting": ("softbox", "reflector", "no flash"),
    "background": ("seamless", "#f7f3ec"),
    "camera angle": ("30deg", "three-quarter", "15% margin"),
    "lens": ("85mm", "f/8"),
    "shadow/props": ("contact shadow", "no props"),
    "style": ("e-commerce hero", "true color", "square crop"),
}

# Empty praise words are not photography decisions; reject them.
FILLER_WORDS = (
    "high quality",
    "8k",
    "masterpiece",
    "stunning",
    "beautiful",
    "amazing",
    "ultra detailed",
    "best quality",
    "perfect",
)


def resolve_output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir).expanduser().resolve()
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1]).expanduser().resolve()
    if Path("/output").is_dir():
        return Path("/output")
    return (Path.cwd() / "output").resolve()


def main():
    failures = []

    words = ENTRY_TEXT.split()
    word_count = len(words)
    if word_count > 120:
        failures.append("word count %d exceeds 120" % word_count)
    if not 105 <= word_count <= 118:
        failures.append("word count %d outside target 105-118" % word_count)

    template, _, example = ENTRY_TEXT.partition("EXAMPLE:")
    template_lower = template.lower()
    example_lower = example.lower()

    slot_count = template.count("[")
    if slot_count != len(TEMPLATE_SLOTS):
        failures.append(
            "template has %d bracket slots, expected %d"
            % (slot_count, len(TEMPLATE_SLOTS))
        )
    if template.count("[") != template.count("]"):
        failures.append("template brackets are unbalanced")
    for slot in TEMPLATE_SLOTS:
        if slot not in template_lower:
            failures.append("template missing slot label: %s" % slot)

    for slot, needles in EXAMPLE_FILLS.items():
        for needle in needles:
            if needle not in example_lower:
                failures.append(
                    "example does not fill %s slot (missing %r)" % (slot, needle)
                )
    if "[" in example or "]" in example:
        failures.append("example still contains bracket placeholders")

    for section_name, section in (("template", template_lower),
                                  ("example", example_lower)):
        if "negative:" not in section:
            failures.append("%s missing negative prompt" % section_name)
        for needle in ("blur", "warped logo"):
            if needle not in section:
                failures.append(
                    "%s negative prompt missing %r" % (section_name, needle)
                )

    full_lower = ENTRY_TEXT.lower()
    for filler in FILLER_WORDS:
        if filler in full_lower:
            failures.append("entry contains filler wording: %r" % filler)

    if not ENTRY_TEXT.isascii():
        failures.append("entry text is not pure ASCII")

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    data = ENTRY_TEXT.encode("ascii")
    with open(output_path, "wb") as handle:
        handle.write(data)
    os.chmod(output_path, 0o644)

    round_trip = output_path.read_bytes()
    if round_trip != data:
        failures.append("output round-trip mismatch")

    repo_entry = Path(__file__).resolve().parent / "entry.txt"
    if not repo_entry.is_file():
        failures.append("committed entry.txt missing next to main.py")
    elif repo_entry.read_bytes() != data:
        failures.append("committed entry.txt differs from ENTRY_TEXT")

    output_mode = stat.S_IMODE(os.stat(output_path).st_mode)
    if output_mode != 0o644:
        failures.append("output mode is %o, expected 644" % output_mode)

    print("Word count: %d (target 105-118, limit 120)" % word_count)
    print("Template slots: %d" % slot_count)
    print("Output file: %s" % output_path)
    print("Output mode: %o" % output_mode)
    print("Round-trip match: %s" % (round_trip == data))
    if failures:
        for failure in failures:
            print("FAIL: %s" % failure)
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
