def bezoek_dorp(state):
    print("\n--- DORP ---")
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
