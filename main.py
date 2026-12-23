"""A bakery that only opens when the household is asleep.

By day the kitchen belongs to people. By night a ginger tabby
in a tiny Santa hat takes over the counter, stirs a mixing bowl
with total concentration, and ferries trays of star shaped
cookies toward a glowing oven. Flour dusts the worktop, the
shift is secret, and the baker has just noticed the viewer
watching, which is why the stare in the picture looks so caught.

This program does not redraw, resize or recompress any of that.
It carries the bundled picture to the requested output path
byte for byte, so the cat arrives exactly as it was baked.
"""

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK_PATH = HERE / "entry.png"
OUTPUT_PATH = Path("/output/entry.png")


def digest_of(data: bytes) -> str:
    """Return the SHA-256 digest of a blob for honest comparison."""
    return hashlib.sha256(data).hexdigest()


def bakery_is_ready(path: Path = ARTWORK_PATH) -> bool:
    """Check the bundled artwork exists and really is a PNG."""
    if not path.exists():
        return False
    data = path.read_bytes()
    return len(data) > 0 and data[:8] == b"\x89PNG\r\n\x1a\n"


def tonight_menu() -> list[str]:
    """List what the night shift is quietly producing."""
    return ["star cookies", "ginger stars", "one very secret loaf"]


def deliver_picture(source: Path = ARTWORK_PATH, target: Path = OUTPUT_PATH) -> Path:
    """Copy the bakery picture to the target without changing it."""
    payload = source.read_bytes()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    return target


def baker_description() -> str:
    """Describe the staff member running the entire night shift."""
    return "one ginger tabby, one tiny Santa hat, zero supervisors"


def copies_match(source: Path = ARTWORK_PATH, target: Path = OUTPUT_PATH) -> bool:
    """Confirm the delivered picture and the original are identical."""
    return digest_of(source.read_bytes()) == digest_of(target.read_bytes())


def main() -> None:
    if not bakery_is_ready():
        raise SystemExit("bundled entry.png is missing or is not a PNG")
    written = deliver_picture()
    blob = written.read_bytes()
    print(f"delivered {written} ({len(blob)} bytes, sha256 {digest_of(blob)[:16]}...)")
    print(f"identical to the bundled picture: {copies_match()}")
    print(f"tonight at the bakery: {', '.join(tonight_menu())}")
    print(f"staff on duty: {baker_description()}")


if __name__ == "__main__":
    main()
