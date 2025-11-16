def bezoek_bos(state):
    print("\n--- BOS ---")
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
