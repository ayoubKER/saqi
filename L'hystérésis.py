humidite =  int(input("Humidité du capteur (%) : "))
pompe_activee = False

if humidite < 30:
    pompe_activee = True

elif humidite >= 60:
    pompe_activee = False

print(pompe_activee)