import os, zipfile

root = "mijn_avontuur"
os.makedirs(root, exist_ok=True)

files = {
"spel.py":"""# spel.py

from state import state
from locatie1 import bezoek_dorp
from locatie2 import bezoek_bos
from locatie3 import bezoek_ruines
from locatie4 import bezoek_taverne
from locatie5 import bezoek_toren

print("Welkom bij het avontuur!")

while True:
    locatie = state["locatie"]

    if state["health"] <= 0:
        print("Je gezondheid is 0. Je bent gestorven!")
        break

    if locatie == "dorp":
        bezoek_dorp(state)
    elif locatie == "bos":
        bezoek_bos(state)
    elif locatie == "ruines":
        bezoek_ruines(state)
    elif locatie == "taverne":
        bezoek_taverne(state)
    elif locatie == "toren":
        bezoek_toren(state)
    else:
        print("Onbekende locatie!")
        break
""",
"state.py":"""state = {
    "health": 10,
    "goud": 0,
    "voorwerpen": [],
    "locatie": "dorp"
}
""",
"locatie1.py":"""def bezoek_dorp(state):
    print("\\n--- DORP ---")
    print("Je staat op het dorpsplein. Een oude man wenkt je.")
    print("1. Praat met de oude man")
    print("2. Ga naar het bos")
    print("3. Ga naar de taverne")

    keuze = input("> ")

    if keuze == "1":
        print("De oude man geeft je een muntstuk.")
        state["goud"] += 1
    elif keuze == "2":
        state["locatie"] = "bos"
    elif keuze == "3":
        state["locatie"] = "taverne"
    else:
        print("Ongeldige keuze.")

    return state
""",
"locatie2.py":"""def bezoek_bos(state):
    print("\\n--- BOS ---")
    print("Het bos is donker en stil. Je hoort iets ritselen.")
    print("1. Onderzoek het geluid")
    print("2. Ga terug naar het dorp")
    print("3. Ga naar de ruïnes")

    keuze = input("> ")

    if keuze == "1":
        print("Een wild dier valt je aan! Je verliest 2 health.")
        state["health"] -= 2
    elif keuze == "2":
        state["locatie"] = "dorp"
    elif keuze == "3":
        state["locatie"] = "ruines"
    else:
        print("Ongeldige keuze.")

    return state
""",
"locatie3.py":"""def bezoek_ruines(state):
    print("\\n--- RUÏNES ---")
    print("Je vindt een mysterieuze kist.")
    print("1. Open de kist")
    print("2. Ga naar het bos")
    print("3. Ga naar de toren")

    keuze = input("> ")

    if keuze == "1":
        if "sleutel" in state["voorwerpen"]:
            print("De kist gaat open! Je vindt 5 goud.")
            state["goud"] += 5
        else:
            print("De kist is op slot.")
    elif keuze == "2":
        state["locatie"] = "bos"
    elif keuze == "3":
        state["locatie"] = "toren"
    else:
        print("Ongeldige keuze.")

    return state
""",
"locatie4.py":"""def bezoek_taverne(state):
    print("\\n--- TAVERNE ---")
    print("De taverne ruikt naar bier en avontuur.")
    print("1. Koop een sleutel (3 goud)")
    print("2. Drink bier (+1 health)")
    print("3. Ga naar het dorp")

    keuze = input("> ")

    if keuze == "1":
        if state["goud"] >= 3:
            print("Je koopt een sleutel.")
            state["goud"] -= 3
            state["voorwerpen"].append("sleutel")
        else:
            print("Je hebt niet genoeg goud!")
    elif keuze == "2":
        print("Je drinkt een stevig bier.")
        state["health"] += 1
    elif keuze == "3":
        state["locatie"] = "dorp"
    else:
        print("Ongeldige keuze.")

    return state
""",
"locatie5.py":"""def bezoek_toren(state):
    print("\\n--- TOREN ---")
    print("Je klimt naar boven. Een schat ligt op een sokkel.")
    print("1. Pak de schat")
    print("2. Ga terug naar de ruïnes")

    keuze = input("> ")

    if keuze == "1":
        print("Je hebt de schat gevonden! Je wint het spel!")
        exit()
    elif keuze == "2":
        state["locatie"] = "ruines"
    else:
        print("Ongeldige keuze.")

    return state
""",
}

# schrijf bestanden
for name, content in files.items():
    with open(os.path.join(root, name), "w") as f:
        f.write(content)

# maak zip
with zipfile.ZipFile("mijn_avontuur.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for name in files:
        z.write(os.path.join(root, name), arcname=os.path.join(root, name))

print("ZIP-bestand gemaakt: mijn_avontuur.zip")