"""The Wi-Fi router's own excuse for dropping the connection.

The router has to sound like the router: blinking lights, a jammed
channel, too many devices staging a coup. The turn is that the
blinking light everyone stares at is not a status indicator at
all — it is the router bluffing, pretending it still runs a house
that clearly runs it.
"""

import os

LINE = (
    "I didn't drop you; your 47 devices staged a coup led by the "
    "fridge, the microwave jammed channel 6, and my blinking light "
    "is just me pretending I still run this house."
)

MAX_CHARS = 200


def check_line(line: str) -> str:
    """Guard the gate rules: one line, non-empty, within the cap."""
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be blank"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    return line


def write_entry(line: str) -> str:
    """Write the line where the judge reads it, /output/entry.txt."""
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def router_morale(devices: int = 47) -> str:
    """The coup arithmetic behind the excuse.

    One laptop is a job. A phone, a TV and a fridge are a shift.
    Forty-seven devices is a parliament, and no router was elected
    to govern a parliament — it was bought to blink in a corner.
    """
    if devices < 5:
        return "still believes it runs the house"
    if devices < 20:
        return "negotiating with the smart fridge"
    return "bluffing with one blinking light"


def main() -> None:
    line = check_line(LINE)
    path = write_entry(line)
    print(f"{line} ({len(line)} chars) -> {path}")
    print("morale:", router_morale(47))


if __name__ == "__main__":
    main()
