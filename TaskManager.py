"fonction gestionnaire de tâches"
import json
from pathlib import Path

FICHIER_TACHES = Path(__file__).parent / "taches.json"


def charger_taches():
    """Charge les tâches enregistrées."""
    if not FICHIER_TACHES.exists():
        return []

    try:
        with FICHIER_TACHES.open("r", encoding="utf-8") as fichier:
            return json.load(fichier)
    except (json.JSONDecodeError, OSError):
        print("Erreur lors de la lecture du fichier des tâches.")
        return []


def sauvegarder_taches(taches):
    """Enregistre les tâches dans un fichier JSON."""
    with FICHIER_TACHES.open("w", encoding="utf-8") as fichier:
        json.dump(taches, fichier, ensure_ascii=False, indent=4)


def ajouter_tache(taches, description):
    if not description.strip():
        return False

    taches.append({
        "description": description.strip(),
        "terminee": False
    })

    sauvegarder_taches(taches)
    return True


def afficher_taches(taches):
    """Affiche toutes les tâches."""
    if not taches:
        print("Aucune tâche enregistrée.")
        return

    for numero, tache in enumerate(taches, start=1):
        statut = "Terminée" if tache["terminee"] else "À faire"
        print(f"{numero}. [{statut}] {tache['description']}")


def terminer_tache(taches, numero):
    """Marque une tâche comme terminée."""
    if numero < 1 or numero > len(taches):
        return False

    taches[numero - 1]["terminee"] = True
    sauvegarder_taches(taches)
    return True


def supprimer_tache(taches, numero):
    """Supprime une tâche."""
    if numero < 1 or numero > len(taches):
        return False

    taches.pop(numero - 1)
    sauvegarder_taches(taches)
    return True