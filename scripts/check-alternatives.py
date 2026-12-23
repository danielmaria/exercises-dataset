#!/usr/bin/env python3
"""Check the `alternatives` field in data/exercises.json.

Errors (exit code 1): an id that does not exist, or an exercise listing itself.
Warnings (exit code 0): an alternative with a different `target` or `body_part`.
The format of the field (id pattern, 1 to 5 unique items) is checked by the schema.

Usage: python3 scripts/check-alternatives.py [path/to/exercises.json]
"""
import json
import sys
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "exercises.json"


def label(exercise):
    return f'{exercise["id"]} {exercise["name"]["en"]}'


def check(exercises):
    by_id = {exercise["id"]: exercise for exercise in exercises}
    errors, warnings = [], []
    for exercise in exercises:
        for alt_id in exercise.get("alternatives", []):
            if alt_id == exercise["id"]:
                errors.append(f"{label(exercise)}: lists itself")
                continue
            alternative = by_id.get(alt_id)
            if alternative is None:
                errors.append(f"{label(exercise)}: id {alt_id} does not exist")
                continue
            for field in ("target", "body_part"):
                if exercise[field] != alternative[field]:
                    warnings.append(
                        f"{label(exercise)} -> {label(alternative)}: "
                        f"{field} differs ({exercise[field]} / {alternative[field]})"
                    )
    return errors, warnings


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PATH
    exercises = json.loads(path.read_text(encoding="utf-8"))
    errors, warnings = check(exercises)

    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}", file=sys.stderr)

    count = sum("alternatives" in exercise for exercise in exercises)
    print(f"{count} exercises with alternatives, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
