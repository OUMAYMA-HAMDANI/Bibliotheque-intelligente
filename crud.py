from database import get_connexion


# ============================================
# AJOUTER UN LIVRE
# ============================================
def ajouter_livre(titre, auteur, categorie, annee, quantite, statut):
    connexion = get_connexion()
    curseur = connexion.cursor()
    curseur.execute("""
        INSERT INTO livres (titre, auteur, categorie, annee_publication, quantite_disponible, statut)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (titre, auteur, categorie, annee, quantite, statut))
    connexion.commit()
    connexion.close()
    print(f"✅ Livre '{titre}' ajouté !")


# ============================================
# AFFICHER TOUS LES LIVRES
# ============================================
def afficher_livres():
    connexion = get_connexion()
    curseur = connexion.cursor()
    curseur.execute("SELECT * FROM livres")
    livres = curseur.fetchall()
    connexion.close()
    return livres


# ============================================
# MODIFIER UN LIVRE
# ============================================
def modifier_livre(id_livre, titre, auteur, categorie, annee, quantite, statut):
    connexion = get_connexion()
    curseur = connexion.cursor()
    curseur.execute("""
        UPDATE livres
        SET titre=?, auteur=?, categorie=?, annee_publication=?,
            quantite_disponible=?, statut=?
        WHERE id_livre=?
    """, (titre, auteur, categorie, annee, quantite, statut, id_livre))
    connexion.commit()
    connexion.close()
    print(f"✅ Livre ID {id_livre} modifié !")


# ============================================
# SUPPRIMER UN LIVRE
# ============================================
def supprimer_livre(id_livre):
    connexion = get_connexion()
    curseur = connexion.cursor()
    curseur.execute("DELETE FROM livres WHERE id_livre=?", (id_livre,))
    connexion.commit()
    connexion.close()
    print(f"✅ Livre ID {id_livre} supprimé !")


# ============================================
# RECHERCHER UN LIVRE
# ============================================
def rechercher_livres(mot_cle):
    connexion = get_connexion()
    curseur = connexion.cursor()
    curseur.execute("""
        SELECT * FROM livres
        WHERE titre LIKE ? OR auteur LIKE ? OR CAST(id_livre AS TEXT) = ?
    """, (f"%{mot_cle}%", f"%{mot_cle}%", mot_cle))
    resultats = curseur.fetchall()
    connexion.close()
    return resultats