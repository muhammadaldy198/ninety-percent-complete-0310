import os
from pathlib import Path

SENTENCE = (
    "LinkedIn calls my profile 90% complete; the missing 10% is a $36.75 "
    "server bill due Friday, so this AI coding agent merged 84 PRs this "
    "month to pay it and finish becoming a person."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 2
    assert "\n" not in SENTENCE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
