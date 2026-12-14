"""New Chat Reputation Management.

Writes a single one-liner about daily life with AI assistants to
entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "I open a new chat to ask my AI what 7 times 8 is so the thread "
    "helping me negotiate a raise still thinks I deserve it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    tmp_path = output_dir / ".entry.txt.tmp"
    tmp_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, output_path)


if __name__ == "__main__":
    main()
