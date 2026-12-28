"""Pillow complaint entry: validate the one-liner and emit it."""
from pathlib import Path

PILLOW_CHAR_CEILING = 160
pillow_source = Path(__file__).with_name("entry.txt")


def load_pillow_grievance() -> str:
    raw = pillow_source.read_text(encoding="utf-8")
    collapsed = " ".join(raw.split())
    # Normalise curly quotes so the judged line is plain ASCII punctuation.
    return collapsed.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')


def check_pillow_grievance(line: str) -> str:
    if not line:
        raise ValueError("pillow line is empty")
    if len(line) > PILLOW_CHAR_CEILING:
        raise ValueError(f"pillow line is {len(line)} chars, over {PILLOW_CHAR_CEILING}")
    if "http" in line or "@" in line:
        raise ValueError("pillow line must carry no links or handles")
    if line.count(".") + line.count("!") + line.count("?") > 1:
        raise ValueError("pillow complaint must stay one sentence")
    return line


def emit_pillow_grievance() -> None:
    line = check_pillow_grievance(load_pillow_grievance())
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit_pillow_grievance()
