
import tkinter as tk
from tkinter import ttk
import random


class ApplicationIrrigation:
    def __init__(self, fenetre):
        self.fenetre = fenetre
        self.fenetre.title("Irrigation intelligente ")
        self.fenetre.geometry("620x460")
        self.fenetre.minsize(560, 420)
        self.fenetre.configure(bg="#f3f6f4")

        # Paramètres de simulation
        self.humidite = 25.0
        self.pompe_activee = False
        self.systeme_en_marche = True
        self.seuil_bas = 30
        self.seuil_haut = 60

        self.construire_interface()
        self.fenetre.update_idletasks()
        self.fenetre.minsize(max(560, fenetre.winfo_reqwidth()),
                             max(420, fenetre.winfo_reqheight()))
        self.controler_pompe()
        self.actualiser_interface()
        self.fenetre.after(1000, self.mettre_a_jour_systeme)

    def construire_interface(self):
        titre = tk.Label(
            self.fenetre,
            text="IRRIGATION INTELLIGENTE",
            font=("Arial", 22, "bold"),
            bg="#f3f6f4",
            fg="#176b45"
        )
        titre.pack(pady=(20, 4))

        sous_titre = tk.Label(
            self.fenetre,
            text="Système d'arrosage automatique - Simulation",
            font=("Arial", 10),
            bg="#f3f6f4",
            fg="#52635a"
        )
        sous_titre.pack(pady=(0, 18))

        principal = tk.Frame(
            self.fenetre,
            bg="white",
            bd=1,
            relief="solid"
        )
        principal.pack(fill="both", expand=True, padx=28, pady=8)

        tk.Label(
            principal,
            text="HUMIDITÉ DU SOL",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#52635a"
        ).pack(pady=(22, 5))

        self.etiquette_humidite = tk.Label(
            principal,
            text="25%",
            font=("Arial", 38, "bold"),
            bg="white",
            fg="#176b45"
        )
        self.etiquette_humidite.pack()

        self.barre_progression = ttk.Progressbar(
            principal,
            orient="horizontal",
            length=390,
            mode="determinate",
            maximum=100
        )
        self.barre_progression.pack(pady=12)

        self.etiquette_pompe = tk.Label(
            principal,
            text="POMPE : ARRÊTÉE",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#b23b3b"
        )
        self.etiquette_pompe.pack(pady=(12, 4))

        self.etiquette_message = tk.Label(
            principal,
            text="Le sol est sec. En attente du contrôle automatique.",
            font=("Arial", 10),
            bg="white",
            fg="#52635a",
            wraplength=480
        )
        self.etiquette_message.pack(pady=6)

        seuils = tk.Label(
            principal,
            text="Démarrage sous 30 % | Arrêt à 60 %",
            font=("Arial", 10),
            bg="white",
            fg="#52635a"
        )
        seuils.pack(pady=(12, 16))

        boutons = tk.Frame(principal, bg="white")
        boutons.pack(pady=(0, 22))

        self.bouton_systeme = tk.Button(
            boutons,
            text="Mettre en pause",
            command=self.changer_etat_systeme,
            font=("Arial", 10, "bold"),
            bg="#176b45",
            fg="white",
            activebackground="#125638",
            activeforeground="white",
            relief="flat",
            padx=16,
            pady=9
        )
        self.bouton_systeme.grid(row=0, column=0, padx=6)

        tk.Button(
            boutons,
            text="Réinitialiser",
            command=self.reinitialiser_simulation,
            font=("Arial", 10, "bold"),
            bg="#e6ece8",
            fg="#263b30",
            activebackground="#d4dfd8",
            relief="flat",
            padx=16,
            pady=9
        ).grid(row=0, column=1, padx=6)

        self.etiquette_etat = tk.Label(
            self.fenetre,
            text="Système : EN MARCHE",
            font=("Arial", 9, "bold"),
            bg="#f3f6f4",
            fg="#176b45"
        )
        self.etiquette_etat.pack(pady=(3, 12))

    def controler_pompe(self):
        # Entre les seuils, conserver la demande d'arrosage.
        if self.humidite < self.seuil_bas:
            self.pompe_activee = True
        elif self.humidite >= self.seuil_haut:
            self.pompe_activee = False

    def mettre_a_jour_systeme(self):
        if self.systeme_en_marche:
            if self.pompe_activee:
                variation = random.uniform(1.5, 2.5)
            else:
                variation = -random.uniform(0.2, 0.8)

            self.humidite = round(max(0, min(100, self.humidite + variation)), 2)
            self.controler_pompe()

        self.actualiser_interface()

        self.fenetre.after(1000, self.mettre_a_jour_systeme)

    def actualiser_interface(self):

        self.etiquette_humidite.config(
            text=f"{self.humidite:.2f}%"
        )

        self.barre_progression["value"] = self.humidite

        if self.pompe_activee and self.systeme_en_marche:

            self.etiquette_pompe.config(
                text="POMPE : ACTIVÉE",
                fg="#176b45"
            )

            self.etiquette_message.config(
                text="Arrosage en cours jusqu'au seuil de 60 %."
            )

        else:

            self.etiquette_pompe.config(
                text="POMPE : ARRÊTÉE",
                fg="#b23b3b"
            )

            if not self.systeme_en_marche:

                self.etiquette_message.config(
                    text="Le système automatique est en pause."
                )

            elif self.humidite >= self.seuil_haut:

                self.etiquette_message.config(
                    text="Le sol est suffisamment humide. La pompe est arrêtée."
                )

            else:

                self.etiquette_message.config(
                    text="L'humidité du sol est acceptable. La pompe est arrêtée."
                )

        if self.systeme_en_marche:

            self.etiquette_etat.config(
                text="Système : EN MARCHE",
                fg="#176b45"
            )

            self.bouton_systeme.config(
                text="Mettre en pause"
            )

        else:

            self.etiquette_etat.config(
                text="Système : EN PAUSE",
                fg="#b07824"
            )

            self.bouton_systeme.config(
                text="Reprendre"
            )

    def changer_etat_systeme(self):

        self.systeme_en_marche = not self.systeme_en_marche

        # La pause conserve la demande pour la reprise.

        self.actualiser_interface()

    def reinitialiser_simulation(self):

        self.humidite = 25.0
        self.pompe_activee = False
        self.systeme_en_marche = True
        self.controler_pompe()
        self.actualiser_interface()


if __name__ == "__main__":

    fenetre = tk.Tk()

    application = ApplicationIrrigation(fenetre)

    fenetre.mainloop()
