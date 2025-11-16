def bezoek_taverne(state):
    print("\n--- TAVERNE ---")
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
