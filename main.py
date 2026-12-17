import os

TEXT = (
    "Iced Matcha Latte: Sift 4 g ceremonial matcha into a bowl, add "
    "40 g water at 75C, and whisk in a W motion for 20 seconds until "
    "frothy and lump-free. Whisk in 12 g honey or sugar syrup while warm so "
    "it dissolves fully. Fill a tall glass with ice, pour in 170 g cold "
    "milk, then drizzle the matcha slowly over the ice (or a spoon) so it "
    "floats as a green layer. Stir before drinking. Tip: never use boiling "
    "water — 75C and a 1:10 matcha-to-water whisk keep it sweet and smooth, "
    "not bitter or gritty."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
