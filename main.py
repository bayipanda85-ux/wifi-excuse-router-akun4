#!/usr/bin/env python3
"""The router explains itself.

Routers get blamed like they chose this. The defence here is a
census: forty-seven devices, a fridge leading the coup, and a
microwave sitting on channel 6 like it pays rent. The blinking
light everyone watches for reassurance turns out to be pure
theatre -- the router performing authority it lost weeks ago.
"""

import os

# Three clauses, escalating: denial, evidence, confession.
CLAUSES = (
    "I didn't drop you;",
    "your 47 devices staged a coup led by the fridge,",
    "the microwave jammed channel 6,",
    "and my blinking light is just me pretending I still run this house.",
)

CHAR_LIMIT = 200


def compose() -> str:
    """Stitch the clauses into the router's one-line statement."""
    return " ".join(CLAUSES)


def audit(text: str) -> dict:
    """Enforce the gate: a single non-empty line within the cap.

    Also sanity-check the voice: the router must speak in first
    person ("I ... my ...") or the excuse reads like a manual.
    """
    if "\n" in text or not text.strip():
        raise ValueError("excuse must be one non-empty line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"{len(text)} chars exceeds {CHAR_LIMIT}")
    if not text.startswith("I ") or " my " not in text:
        raise ValueError("the router must defend itself in first person")
    return {"chars": len(text), "words": len(text.split())}


def save(text: str, folders=("/output", "output")) -> str:
    """Write entry.txt into the first folder that accepts it.

    /output is where the judge looks, but locally it may exist and
    still refuse writes, so the fallback covers the write itself,
    not just folder creation. Writing through a temporary sibling
    and os.replace means the statement is never seen half-typed.
    """
    last_error = None
    for folder in folders:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            tmp_path = path + ".tmp"
            with open(tmp_path, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            os.chmod(tmp_path, 0o644)
            os.replace(tmp_path, path)
            return path
        except OSError as error:  # try the next candidate folder
            last_error = error
    raise last_error


def main() -> None:
    text = compose()
    stats = audit(text)
    where = save(text)
    print(f"{text} [{stats['chars']} chars, {stats['words']} words] -> {where}")


if __name__ == "__main__":
    main()
