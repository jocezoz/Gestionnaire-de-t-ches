"Task Manager fonctions"
import json
from pathlib import Path

FICHIER_TACHES = Path(__file__).parent / "taches.json"


def charger_taches():
    if not FICHIER_TACHES.exists():
        return []

    try:
        with FICHIER_TACHES.open("r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (json.JSONDecodeError, OSError):
        print("Erreur lors de la lecture du fichier des tâches.")
        return []


def sauvegarder_taches(taches):
    with FICHIER_TACHES.open("w", encoding="utf-8") as fichier:
        json.dump(taches, fichier, ensure_ascii=False, indent=4)


def ajouter_tache(taches, description, priorite="Moyenne"):
    if not description.strip():
        return False

    if priorite not in ["Haute", "Moyenne", "Basse"]:
        return False

    taches.append({
        "description": description.strip(),
        "terminee": False,
        "priorite": priorite
    })

    sauvegarder_taches(taches)
    return True


def afficher_taches(taches):
    if not taches:
        print("Aucune tâche enregistrée.")
        return

    for numero, tache in enumerate(taches, start=1):
        statut = "Terminée" if tache["terminee"] else "À faire"
        priorite = tache.get("priorite", "Moyenne")

        print(
            f"{numero}. [{statut}] "
            f"[Priorité : {priorite}] "
            f"{tache['description']}"
        )


def terminer_tache(taches, numero):
    if numero < 1 or numero > len(taches):
        return False

    taches[numero - 1]["terminee"] = True
    sauvegarder_taches(taches)
    return True


def supprimer_tache(taches, numero):
    if numero < 1 or numero > len(taches):
        return False

    taches.pop(numero - 1)
    sauvegarder_taches(taches)
    return True


def modifier_tache(taches, numero, nouvelle_description):
    if numero < 1 or numero > len(taches):
        return False

    if not nouvelle_description.strip():
        return False

    taches[numero - 1]["description"] = nouvelle_description.strip()
    sauvegarder_taches(taches)
    return True

def rechercher_tache(taches, mot_cle):
    resultats = []

    for numero, tache in enumerate(taches, start=1):
        if mot_cle.lower() in tache["description"].lower():
            resultats.append((numero, tache))

    return resultats