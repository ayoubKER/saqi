class Irrigation:
    def __init__(self):
        self.pompe_activee = False  # Au depart, la pompe est arretee.

    def controler_pompe(self, humidite):
        self.humidite = humidite
        if self.humidite < 30:
            self.pompe_activee = True
        elif self.humidite >= 60:
            self.pompe_activee = False
        # Entre 30 % inclus et 60 % exclus, on garde l'etat precedent.


if __name__ == "__main__":
    jardin = Irrigation()
    for mesure in [25, 40, 60, 40, 30, 29]:
        jardin.controler_pompe(mesure)
        etat = "ON" if jardin.pompe_activee else "OFF"
        print(f"Humidite : {jardin.humidite} %  |  Pompe : {etat}")
