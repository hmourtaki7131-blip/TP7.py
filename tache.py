
from datetime import datetime
import copy


class ValidationMixin:
    def valider(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre est obligatoire.")


class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_description(self):
        ancienne_description = copy.deepcopy(self.description)
        self.historique.append(ancienne_description)


class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        HistoriqueMixin.__init__(self)
        self.valider()
        self.journaliser(f"Création de la tâche : {self.titre}")

    def mettre_a_jour(self, description):
        self.valider()
        self.enregistrer_description()
        self.description = description
        self.journaliser(f"Modification de la tâche : {self.titre}")

    def afficher_historique(self):
        print("Historique des descriptions :")
        for i, description in enumerate(self.historique, start=1):
            print(f"Version {i} : {description}")


# Exemple d'utilisation
tache = Tache("Révision Python", "Réviser les classes")

tache.mettre_a_jour("Réviser les mixins")
tache.mettre_a_jour("Faire les exercices")

print("Description actuelle :", tache.description)
tache.afficher_historique()
