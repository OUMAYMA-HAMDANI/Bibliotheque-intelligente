import google.generativeai as genai
from crud import afficher_livres

# ============================================
# CONFIGURATION GEMINI
# ============================================
CLE_API = "AIzaSyBetqjYPy53NThlnhvlJjIO4RV_YPQVLb0"  # ← Remplace par ta vraie clé
genai.configure(api_key=CLE_API)
model = genai.GenerativeModel("gemini-2.5-flash")


# ============================================
# FONCTION PRINCIPALE DU CHATBOT
# ============================================
def poser_question(question):
    """Envoie une question à Gemini avec le contexte de la bibliothèque."""

    # Récupère tous les livres de la base de données
    livres = afficher_livres()

    # Transforme les livres en texte lisible pour Gemini
    liste_livres = ""
    for livre in livres:
        liste_livres += (
            f"- ID: {livre['id_livre']} | Titre: {livre['titre']} | "
            f"Auteur: {livre['auteur']} | Catégorie: {livre['categorie']} | "
            f"Année: {livre['annee_publication']} | "
            f"Quantité: {livre['quantite_disponible']} | "
            f"Statut: {livre['statut']}\n"
        )

    # Prompt envoyé à Gemini
    prompt = f"""
Tu es un assistant intelligent pour une bibliothèque.
Voici la liste complète des livres disponibles dans la bibliothèque :

{liste_livres}

Réponds en français à la question suivante en te basant uniquement sur ces données :
Question : {question}

Si le livre n'existe pas dans la liste, dis-le clairement.
"""

    # Envoie le prompt à Gemini et récupère la réponse
    reponse = model.generate_content(prompt)
    return reponse.text