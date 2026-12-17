"Main de Task Manager"
from TaskManager import (
    charger_taches,
    ajouter_tache,
    afficher_taches,
    terminer_tache,
    supprimer_tache,
    modifier_tache,
    rechercher_tache
)

def main():
    taches = charger_taches()

    while True:
        print("\n===== TASK MANAGER =====")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Terminer une tâche")
        print("4. Supprimer une tâche")
        print("5. Modifier une tâche")
        print("6. Quitter")
        print("7. Rechercher une tâche")

        choix = input("Choisissez une option : ")

        if choix == "1":
            description = input("Description de la tâche : ")

            print("\nChoisissez une priorité :")
            print("1. Haute")
            print("2. Moyenne")
            print("3. Basse")

            choix_priorite = input("Votre choix : ")
            priorites = {
                "1": "Haute",
               "2": "Moyenne",
                "3": "Basse"
            }

            if choix_priorite not in priorites:
                print("Priorité invalide.")
                continue

            priorite = priorites[choix_priorite]

            if ajouter_tache(taches, description, priorite):
                print("Tâche ajoutée avec succès !")
            else:
                print("La description ne peut pas être vide.")

        elif choix == "2":
            afficher_taches(taches)

        elif choix == "3":
            afficher_taches(taches)
            if not taches:
                continue

            try:
                numero = int(input("Numéro de la tâche à terminer : "))
                if terminer_tache(taches, numero):
                    print("Tâche marquée comme terminée !")
                else:
                    print("Numéro de tâche invalide.")
            except ValueError:
                print("Veuillez saisir un nombre.")

        elif choix == "4":
            afficher_taches(taches)
            if not taches:
                continue

            try:
                numero = int(input("Numéro de la tâche à supprimer : "))
                if supprimer_tache(taches, numero):
                    print("Tâche supprimée avec succès !")
                else:
                    print("Numéro de tâche invalide.")
            except ValueError:
                print("Veuillez saisir un nombre.")

        elif choix == "5":
            afficher_taches(taches)
            if not taches:
                continue

            try:
                numero = int(input("Numéro de la tâche à modifier : "))
                nouvelle_description = input("Nouvelle description : ")

                if modifier_tache(taches, numero, nouvelle_description):
                    print("Tâche modifiée avec succès !")
                else:
                    print("Numéro invalide ou description vide.")
            except ValueError:
                print("Veuillez saisir un nombre.")

        elif choix == "6":
            print("Au revoir !")
            break
        elif choix == "7":
            mot_cle = input("Mot à rechercher : ").strip()

            if not mot_cle:
                print("Veuillez saisir un mot.")
                continue

            resultats = rechercher_tache(taches, mot_cle)

            if resultats:
                print("\nRésultats de la recherche :")
                for numero, tache in resultats:
                    statut = "Terminée" if tache["terminee"] else "À faire"
                    priorite = tache.get("priorite", "Moyenne")
                    print(
                        f"{numero}. [{statut}] "
                        f"[Priorité : {priorite}] "
                        f"{tache['description']}"
                    )
            else:
                print("Aucune tâche correspondante trouvée.")
        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    main()
