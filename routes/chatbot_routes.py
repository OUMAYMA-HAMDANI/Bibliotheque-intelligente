from flask import Blueprint, jsonify, request
from chatbot import poser_question

# Blueprint = groupe de routes pour le chatbot
chatbot_bp = Blueprint("chatbot", __name__)


# POST /chat — Poser une question au chatbot
@chatbot_bp.route("/chat", methods=["POST"])
def chat():
    data = request.json
    question = data.get("question", "")

    if not question:
        return jsonify({"erreur": "Question vide !"}), 400

    reponse = poser_question(question)
    return jsonify({"reponse": reponse})