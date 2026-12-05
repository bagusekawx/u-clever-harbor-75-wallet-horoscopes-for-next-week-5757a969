"""Wallet horoscope emitter: prints one forecast line for next week.

The forecast is fixed text; the program's only job is to land it in the
output directory the grader mounts, byte-for-byte identical every run.
"""

import os
from pathlib import Path

FORECAST_LINE = (
    "Your wallet enters its villain era: a forgotten airdrop claims you, "
    "then gas fees claim the airdrop."
)


ENTRY_FILENAME = "entry.txt"


def horoscope_destination() -> Path:
    """Resolve where the entry file belongs for this run."""
    mounted = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    base_dir = Path(mounted) if mounted else Path("/output")
    return base_dir.joinpath(ENTRY_FILENAME)


def cast_forecast() -> Path:
    """Write the horoscope line to disk and return the path used."""
    target = horoscope_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORECAST_LINE, encoding="utf-8")
    return target


if __name__ == "__main__":
    landed_at = cast_forecast()
    print(f"horoscope written to {landed_at}")
