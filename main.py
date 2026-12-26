"""Write the one-sentence morning lie to the output folder."""
import os
from pathlib import Path

ENTRY = (
    "I'll just check the weather on my phone, I whisper at 6:12, "
    "already three group chats deep with my shoes still by the door."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    destination.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {destination} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
