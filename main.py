"""Emergency-broccoli protocol: emit one already-broken resolution.

The joke lives in the gap between four heroic minutes of discipline
and the cupcake that was, frankly, premeditated.
"""

from pathlib import Path

# The whole entry. One line, no sequel, no apology tour.
CUPCAKE_CONFESSION = (
    "My 2026 resolution was no sugar, so at 12:04 a.m. I celebrated "
    "surviving four minutes with a cupcake I'd labeled 'emergency broccoli.'"
)

OUTPUT_FILE = Path("/output/entry.txt")
MAX_CHARS = 160


def check_the_damage(line: str) -> str:
    """Refuse anything that is not a single, contest-sized line."""
    if "\n" in line or "\r" in line:
        raise ValueError("The confession must stay on one line.")
    if not line.strip():
        raise ValueError("An empty resolution is cheating.")
    if line != line.strip():
        raise ValueError("No padding the confession with stray spaces.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Too long: {len(line)} characters, limit {MAX_CHARS}.")
    return line


def serve_the_cupcake() -> None:
    line = check_the_damage(CUPCAKE_CONFESSION)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    serve_the_cupcake()
