# SPDX-License-Identifier: MIT
"""Restaurant review written by the kitchen smoke detector.

Fast laugh up front (the detector does not clap, it screams), then a
vivid, relatable burnt-lasagna scene: standing ovation, encores, and a
fire extinguisher served as dessert. Two stars keeps the review voice.
"""

REVIEW = (
    "Two stars. I don't clap, I scream — and tonight's lasagna got a "
    "standing ovation, two encores, and a fire extinguisher for dessert."
)

LIMIT = 180


def build_review() -> str:
    """Assemble and validate the one-line review."""
    text = " ".join(REVIEW.split())
    assert text, "review is empty"
    assert len(text) <= LIMIT, f"{len(text)} chars exceeds {LIMIT}"
    assert text.count("\n") == 0, "review must stay on one line"
    return text


def save(text: str) -> str:
    """Persist the review to /output/entry.txt (fallback: ./output/)."""
    from pathlib import Path

    candidates = [Path("/output"), Path.cwd() / "output"]
    for folder in candidates:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return str(target)
        except OSError:
            pass
    raise OSError("no writable output directory found")


if __name__ == "__main__":
    review = build_review()
    destination = save(review)
    print(review)
    print(f"({len(review)}/{LIMIT} chars, saved to {destination})")
