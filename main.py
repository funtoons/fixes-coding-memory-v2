"""Write the one-sentence system-prompt fix for coding agents."""

import os

LINE = (
    "Verify imports, signatures, and return types against the installed "
    "version, not your memory; your memory is the deprecated API."
)


def main() -> None:
    assert 1 <= len(LINE) < 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
