"""Entry program: emits a single midnight-fridge joke line.

The bounty gate reads /output/entry.txt, so this script's whole job is
to place exactly one sentence there (falling back to a local file when
/output is not writable, e.g. during a quick manual run).
"""

from pathlib import Path

JOKE = (
    "At midnight I open the fridge for a surprise inspection, even though "
    "we both know I came for the slice of cake I hid from myself at dinner."
)

MAX_CHARS = 280


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the one-sentence gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line length outside the gate's 1..280 window")
    if "\n" in text or text != text.strip():
        raise ValueError("line must be a single trimmed sentence")
    return text


def destination() -> Path:
    """Prefer the grader's /output directory; else write beside the cwd."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        return out_dir / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    destination().write_text(validate(JOKE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
