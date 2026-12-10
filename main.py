"""Your Mom's Most Repeated Line — make.fun entry.

The line works because it is specific, not generic. The specific detail is
the grandmother: the threat is not the cold, it is grandma seeing the kid
without a jacket and blaming mom. That is the absurd logic at its heart —
a jacket in summer, demanded not for warmth but for the family optics.
One command carries the whole mom: the order, the dismissal of any
objection ("I don't care if it's summer"), and the real reason she gives
it, which is her own mother judging her.
"""

LINE = "Put a jacket on before you go out \u2014 I don't care if it's summer, your grandmother will see you and blame me."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    import os

    # Length guard: mirrors the bounty gate — the sealed scorer requires 1-200 chars.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"LINE must be 1-200 characters, got {len(LINE)}")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
