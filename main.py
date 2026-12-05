#!/usr/bin/env python3
"""The Hundred Play Pitch Jam entry.

Writes one four-line game pitch (Name, Hook, Core loop, Why replay)
to /output/entry.txt. Standard library only, deterministic, no network.
"""

import os

PITCH = (
    "Name: Foldtown Post\n"
    "Hook: You are the only postman in a town printed on a single sheet "
    "of paper, and every night someone refolds it.\n"
    "Core loop: In the first thirty seconds you pick up three letters, "
    "fold the map's edge to bridge two streets, and race the ink as it "
    "dries before your route vanishes.\n"
    "Why replay: Each dawn the town is refolded from a new shuffle of its "
    "twelve street tiles, the residents move house, and every letter you "
    "deliver rewrites who trusts you, so no two rounds share a map, a "
    "route, or a grudge.\n"
)


def check_pitch(text: str) -> None:
    """Fail loudly if the pitch would fail the competition gate."""
    lines = text.strip().splitlines()
    assert len(lines) == 4, f"pitch must be exactly 4 lines, got {len(lines)}"
    assert 1 <= len(text) <= 800, f"pitch must be 1-800 chars, got {len(text)}"
    assert len(text.split()) <= 120, "pitch must be at most 120 words"
    assert text.strip(), "pitch must not be only whitespace"


def main() -> None:
    check_pitch(PITCH)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
