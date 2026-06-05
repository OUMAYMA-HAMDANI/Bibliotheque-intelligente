import customtkinter as ctk
from chatbot import poser_question


class PageChatbot(ctk.CTkFrame):
    """Page du chatbot IA."""

    def __init__(self, parent):
        super().__init__(parent)

        # Titre
        ctk.CTkLabel(
            self, text="🤖 Chatbot IA",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=15)

        # Zone d'affichage des messages
        self.zone_messages = ctk.CTkTextbox(self, height=400, state="disabled")
        self.zone_messages.pack(padx=20, pady=10, fill="both", expand=True)

        # Zone de saisie en bas
        self.frame_saisie = ctk.CTkFrame(self)
        self.frame_saisie.pack(padx=20, pady=10, fill="x")

        self.entry_question = ctk.CTkEntry(
            self.frame_saisie,
            placeholder_text="Pose ta question ici...",
            width=500
        )
        self.entry_question.pack(side="left", padx=10, pady=10, fill="x", expand=True)

        ctk.CTkButton(
            self.frame_saisie,
            text="Envoyer ✈️",
            command=self.envoyer,
            width=100
        ).pack(side="right", padx=10)

        # Message de bienvenue
        self.afficher_message("🤖 Assistant", "Bonjour ! Je suis ton assistant bibliothèque. Pose-moi une question sur les livres !")

        # Permet d'envoyer avec la touche Entrée
        self.entry_question.bind("<Return>", lambda e: self.envoyer())

    def afficher_message(self, auteur, message):
        """Affiche un message dans la zone de conversation."""
        self.zone_messages.configure(state="normal")
        self.zone_messages.insert("end", f"\n{auteur} :\n{message}\n")
        self.zone_messages.insert("end", "-" * 50 + "\n")
        self.zone_messages.configure(state="disabled")
        self.zone_messages.see("end")  # Scroll automatique vers le bas

    def envoyer(self):
        """Envoie la question au chatbot et affiche la réponse."""
        question = self.entry_question.get().strip()

        if question == "":
            return

        # Affiche la question de l'utilisateur
        self.afficher_message("👤 Toi", question)

        # Vide le champ de saisie
        self.entry_question.delete(0, "end")

        # Affiche un message d'attente
        self.afficher_message("🤖 Assistant", "⏳ Je cherche dans la bibliothèque...")

        # Appelle Gemini
        try:
            reponse = poser_question(question)
            self.afficher_message("🤖 Assistant", reponse)
        except Exception as e:
            self.afficher_message("❌ Erreur", str(e))