otazky = [
    ("Kolik je 2+ 1?", "3",)
    ("Hlavní město ČR?", "Praha")
]
body = 0
for otazka, spravna in otazky:
    odpoved = input(f"{otazka} Zadejte Správnou odpověď")
    if odpoved == spravna:
        print("správně")
        body += 1
    else:
        print("špatně")
    input(f"Získal jsi: {body} bodů/y")        