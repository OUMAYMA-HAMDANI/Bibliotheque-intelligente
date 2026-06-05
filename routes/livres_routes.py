from flask import Blueprint, jsonify, request
from crud import ajouter_livre, afficher_livres, modifier_livre, supprimer_livre, rechercher_livres

# Blueprint = groupe de routes pour les livres
livres_bp = Blueprint("livres", __name__)


# GET /livres — Afficher tous les livres
@livres_bp.route("/livres", methods=["GET"])
def get_livres():
    livres = afficher_livres()
    return jsonify([dict(l) for l in livres])


# POST /livres — Ajouter un livre
@livres_bp.route("/livres", methods=["POST"])
def post_livre():
    data = request.json
    ajouter_livre(
        data["titre"],
        data["auteur"],
        data["categorie"],
        data["annee_publication"],
        data["quantite_disponible"],
        data["statut"]
    )
    return jsonify({"message": "✅ Livre ajouté !"}), 201


# PUT /livres/<id> — Modifier un livre
@livres_bp.route("/livres/<int:id_livre>", methods=["PUT"])
def put_livre(id_livre):
    data = request.json
    modifier_livre(
        id_livre,
        data["titre"],
        data["auteur"],
        data["categorie"],
        data["annee_publication"],
        data["quantite_disponible"],
        data["statut"]
    )
    return jsonify({"message": "✅ Livre modifié !"})


# DELETE /livres/<id> — Supprimer un livre
@livres_bp.route("/livres/<int:id_livre>", methods=["DELETE"])
def delete_livre(id_livre):
    supprimer_livre(id_livre)
    return jsonify({"message": "✅ Livre supprimé !"})


# GET /livres/recherche?mot=... — Rechercher un livre
@livres_bp.route("/livres/recherche", methods=["GET"])
def get_recherche():
    mot = request.args.get("mot", "")
    resultats = rechercher_livres(mot)
    return jsonify([dict(r) for r in resultats])