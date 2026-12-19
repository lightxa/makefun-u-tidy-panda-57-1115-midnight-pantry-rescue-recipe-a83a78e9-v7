"""Midnight pantry rescue recipe card entry."""

from pathlib import Path

ENTRY = """MIDNIGHT RED LENTIL COCONUT DAL (one pot, no soaking)
Serves 1 in 18 minutes. Creamy, warming, forgiving.
Need: 100 g red lentils, rinsed; 300 ml water (1 to 3 ratio); 100 ml tinned coconut milk; 1 tbsp oil; 1 tsp curry powder; 1/2 tsp turmeric; 1/2 tsp garlic powder; 1/2 tsp salt; 80 g frozen spinach or peas; 1 tsp lemon juice; chilli flakes.
1. Pot on medium: warm oil, stir curry powder, turmeric and garlic 20 seconds until toasted, not burnt.
2. Add lentils and water. Simmer 12 minutes, stirring twice, until lentils collapse into thick porridge.
3. Stir in coconut milk, salt and frozen greens. Cook 2 minutes until wilted and dal coats a spoon.
4. Off heat: lemon and chilli. Rest 1 minute. Eat over rice, toast, or straight from the pot.
Pro tip: red lentils break down on purpose, so never undercook them; if dal thickens too far, splash in hot water 2 tbsp at a time until it pours like soup again."""


def validate(entry: str) -> None:
    if not 600 <= len(entry) <= 950:
        raise ValueError("Recipe card must stay between 600 and 950 characters")
    for required in ("Need:", "Pro tip:", "1 to 3 ratio"):
        if required not in entry:
            raise ValueError(f"Recipe card is missing {required}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
