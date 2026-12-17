import os

TEXT = (
    "Perfect Iced Matcha Latte: Sift 4 g ceremonial matcha into a bowl, add "
    "40 g water at 75C, and whisk in a fast W motion for 20 seconds until "
    "frothy with no lumps. Whisk in 12 g honey or sugar syrup. Fill a tall "
    "glass with ice, pour in 170 g cold milk, then pour the matcha slowly "
    "over the ice so it floats in a green layer. Stir before drinking. "
    "Tip: keep the water at 75C, never boiling — hotter water turns matcha "
    "bitter, and a 1:10 matcha-to-water whisk makes it smooth, not gritty."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
