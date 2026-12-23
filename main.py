"""The fridge writes your dating profile: one egg, year six."""

from pathlib import Path

# One egg on guard duty; the emergency has never once reported in.
PROFILE = (
    "Owner keeps one egg for emergencies. "
    "The emergency remains undefined. Year six."
)
CAP = 200


def swipe() -> None:
    assert 1 <= len(PROFILE) <= CAP, len(PROFILE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PROFILE + "\n", encoding="utf-8")


if __name__ == "__main__":
    swipe()
