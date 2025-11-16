def bezoek_ruines(state):
    print("\n--- RUÏNES ---")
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
