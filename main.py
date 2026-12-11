#!/usr/bin/env python3
"""Write one 3-ingredient recipe line that tastes expensive.

The line is built around exactly three ordinary ingredients -- chicken
thighs, cabbage, and butter -- and one elevating trick a home cook can
actually repeat: leave the skin alone in a hot pan for a full 12 minutes
so it turns shattering-crisp, char the cabbage in the rendered chicken
fat instead of wasting that flavour, then swirl in cold butter off the
heat so the pan juices turn into a glossy sauce.  Specifics (4 thighs,
12 minutes, untouched, cold butter) make it cookable tonight, while
"shattering-crisp", "char" and "glossy pan sauce" describe the kind of
plate an expensive bistro would serve -- from three cheap ingredients.
Review pass (parent, before submit): exactly three ingredients named,
no fourth hiding in the method; 154 of 160 characters.
"""

from pathlib import Path

# The single judged line.  Exactly three ingredients are named, and no
# fourth ingredient (not even lemon, herbs or salt) sneaks in, so the
# "3-ingredient" promise is literally true.
LINE = (
    "Sear 4 chicken thighs skin-down, untouched, 12 minutes till "
    "shattering-crisp; char cabbage wedges in the fat, swirl in cold "
    "butter for a glossy pan sauce."
)

# The gate in RULES.txt: UTF-8 text of 1 to 160 characters.
MAX_CHARS = 160

# The three, and only three, ingredients the line may name.
INGREDIENTS = ("chicken thighs", "cabbage", "butter")

# Words that carry the elevating trick; all must survive any edit.
TRICK_WORDS = ("untouched", "12 minutes", "char", "cold butter", "glossy")

# Fine-dining signals that sell the result without vague poetry.
RESULT_WORDS = ("shattering-crisp", "pan sauce")


def validate(line: str) -> None:
    """Fail loudly rather than submit a line the gate or judge rejects."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        if ingredient not in lowered:
            raise ValueError(f"missing ingredient: {ingredient}")
    for word in TRICK_WORDS + RESULT_WORDS:
        if word not in lowered:
            raise ValueError(f"missing elevating detail: {word}")


def output_path() -> Path:
    """The grader reads /output/entry.txt; fall back locally for testing."""
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        probe = grader_dir / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local_dir = Path(__file__).resolve().parent / "output"
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    validate(LINE)
    path = output_path()
    path.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
