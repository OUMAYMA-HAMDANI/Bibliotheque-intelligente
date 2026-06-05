from database import initialiser_base
from flask import Flask
from routes.livres_routes import livres_bp
from routes.chatbot_routes import chatbot_bp
import threading
import time
from interface.app import Application


# Création de l'application Flask
app_flask = Flask(__name__)

# Enregistrement des routes
app_flask.register_blueprint(livres_bp)
app_flask.register_blueprint(chatbot_bp)


def lancer_flask():
    """Lance Flask en arrière-plan."""
    app_flask.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)


if __name__ == "__main__":
    # Initialise la base de données
    initialiser_base()

    # Lance Flask dans un thread séparé
    thread = threading.Thread(target=lancer_flask, daemon=True)
    thread.start()

    # Attendre que Flask démarre vraiment
    time.sleep(2)
    print("✅ Serveur Flask lancé sur http://localhost:5000")

    # Lance l'interface graphique
    app = Application()
    app.mainloop()