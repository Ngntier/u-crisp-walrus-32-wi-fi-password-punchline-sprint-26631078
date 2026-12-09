"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path


def entry_text() -> str:
    """Return the one-line joke, at most 140 characters."""
    parts = [
        "Dad made the Wi-Fi password his apology to Mum,",
        "so guests must type 'sorryIforgotOurAnniversary' to get online.",
    ]
    return " ".join(parts)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    assert 1 <= len(text) <= 140
    assert "\n" not in text
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
