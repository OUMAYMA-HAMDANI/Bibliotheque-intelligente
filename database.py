import sqlite3  # Bibliothèque intégrée à Python pour SQLite

# Nom du fichier de base de données
NOM_BASE = "bibliotheque.db"


def get_connexion():
    """Ouvre et retourne une connexion à la base de données."""
    connexion = sqlite3.connect(NOM_BASE)
    # Cette ligne permet d'accéder aux colonnes par leur nom
    connexion.row_factory = sqlite3.Row
    return connexion


def initialiser_base():
    """Crée la table livres si elle n'existe pas encore."""
    connexion = get_connexion()
    curseur = connexion.cursor()

    curseur.execute("""
        CREATE TABLE IF NOT EXISTS livres (
            id_livre            INTEGER PRIMARY KEY AUTOINCREMENT,
            titre               TEXT    NOT NULL,
            auteur              TEXT    NOT NULL,
            categorie           TEXT    NOT NULL,
            annee_publication   INTEGER NOT NULL,
            quantite_disponible INTEGER DEFAULT 1,
            statut              TEXT    DEFAULT 'disponible'
        )
    """)

    connexion.commit()
    connexion.close()
    print("✅ Base de données prête !")