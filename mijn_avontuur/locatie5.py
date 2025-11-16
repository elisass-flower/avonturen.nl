def bezoek_toren(state):
    print("\n--- TOREN ---")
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
