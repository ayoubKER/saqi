humidite_precedente = int(input("Humidité precedente (%) : "))
humidite_actuelle = float(input("Humidité actuelle (%) : "))


if humidite_precedente < 30:
    pompe_activee = True

elif humidite_precedente >= 60:
    pompe_activee = False

else:
    pompe_activee = input("État précédent de la pompe (ON/OFF) : ").upper() == "ON"

if humidite_actuelle < 30:
    pompe_activee = True

elif humidite_actuelle >= 60:
    pompe_activee = False

if pompe_activee:
    print("Pompe activée")
else:
    print("Pompe arrêtée")