"""Midnight pantry rescue recipe card."""

ENTRY = """MIDNIGHT PANTRY RESCUE: CRISPY CHICKPEA NOODLES
Ingredients: 1 pack instant noodles, 1/2 can chickpeas (drained), 1 tbsp oil, 1 tsp soy sauce, 1/2 tsp chili flakes, 1 tsp sugar, handful frozen peas, squeeze of lemon.
Method:
1. Boil noodles 2 minutes in 400ml water; keep 100ml noodle water, drain.
2. Fry chickpeas in oil 4 minutes until crisp at the edges; add peas for 1 minute.
3. Add noodles, soy sauce, sugar, chili and noodle water; toss 60 seconds until glossy.
4. Finish with lemon. Eat straight from the pan, standing up, like a raccoon with standards.
Pro tip: smash a few chickpeas into the sauce—it turns starchy water into a creamy coating with zero cream."""


def validate(entry: str) -> str:
    if not 600 <= len(entry) <= 950:
        raise SystemExit(f"card must be 600-950 chars, got {len(entry)}")
    for section in ("Ingredients:", "Method:", "Pro tip:"):
        if section not in entry:
            raise SystemExit(f"missing section: {section}")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
