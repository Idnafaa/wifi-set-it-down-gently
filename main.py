"""Write the router's one-line excuse to entry.txt in the output dir."""

import os
from pathlib import Path

# The excuse, in the Wi-Fi's own voice: it did not drop anything,
# it finally put down a load nobody thanked it for carrying.
EXCUSE_PARTS = (
    "I didn't drop the connection, I set it down gently — ",
    "I've been carrying 47 devices, three 4K streams, ",
    "and your cousin who 'only checks email.'",
)


def excuse() -> str:
    """Assemble the single line the judge will read."""
    return "".join(EXCUSE_PARTS)


def resolve_output_dir() -> Path:
    """Prefer the harness-provided directory, else the sandbox /output."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        configured = os.environ.get(variable)
        if configured:
            return Path(configured)
    return Path("/output")


def main() -> None:
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
