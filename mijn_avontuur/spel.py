# spel.py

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
