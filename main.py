"""The cat explains the mug incident, unrepentant."""

EXCUSE = (
    "I knocked your mug off at 6:12 because it had been staring at me since "
    "Tuesday, and frankly, gravity needed a witness."
)


def cat_says():
    return EXCUSE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(cat_says())
