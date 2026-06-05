import customtkinter as ctk
from interface.page_livres import PageLivres

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

BLEU_FONCE = "#1a237e"
BLEU_MOYEN = "#1565C0"
BLEU_CLAIR = "#E3F2FD"
BLANC      = "#FFFFFF"
GRIS_CLAIR = "#F5F7FA"


class Application(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("📚 Bibliothèque Intelligente")
        self.geometry("1100x700")
        self.configure(fg_color=GRIS_CLAIR)
        self.resizable(True, True)

        # ── Sidebar ──
        self.sidebar = ctk.CTkFrame(self, width=220, fg_color=BLEU_FONCE, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo
        ctk.CTkLabel(self.sidebar, text="📚", font=ctk.CTkFont(size=40),
                     text_color=BLANC).pack(pady=(30, 5))
        ctk.CTkLabel(self.sidebar, text="Bibliothèque",
                     font=ctk.CTkFont(size=18, weight="bold"),
                     text_color=BLANC).pack()
        ctk.CTkLabel(self.sidebar, text="Intelligente",
                     font=ctk.CTkFont(size=12),
                     text_color="#90CAF9").pack(pady=(0, 20))

        ctk.CTkFrame(self.sidebar, height=1, fg_color="#3949AB").pack(fill="x", padx=20, pady=8)

        # ── Titre section ──
        ctk.CTkLabel(self.sidebar, text="GESTION LIVRES",
                     font=ctk.CTkFont(size=10, weight="bold"),
                     text_color="#90CAF9").pack(anchor="w", padx=20, pady=(10, 4))

        # ── Boutons actions ──
        self.page_livres_ref = None

        self._nav_btn("➕  Ajouter un livre",    self._ouvrir_ajouter)
        self._nav_btn("✏️  Modifier un livre",   self._ouvrir_modifier)
        self._nav_btn("🗑️  Supprimer un livre",  self._ouvrir_supprimer)
        self._nav_btn("🔍  Rechercher",           self._ouvrir_rechercher)

        ctk.CTkFrame(self.sidebar, height=1, fg_color="#3949AB").pack(fill="x", padx=20, pady=8)

        ctk.CTkLabel(self.sidebar, text="NAVIGATION",
                     font=ctk.CTkFont(size=10, weight="bold"),
                     text_color="#90CAF9").pack(anchor="w", padx=20, pady=(10, 4))

        self._nav_btn("📋  Tous les livres", self._actualiser)

        # Bas sidebar
        ctk.CTkFrame(self.sidebar, height=1, fg_color="#3949AB").pack(
            fill="x", padx=20, pady=5, side="bottom")
        ctk.CTkLabel(self.sidebar, text="v1.0 — 2025-2026",
                     font=ctk.CTkFont(size=11),
                     text_color="#90CAF9").pack(side="bottom", pady=10)

        # ── Zone principale ──
        self.zone_principale = ctk.CTkFrame(self, fg_color=GRIS_CLAIR, corner_radius=0)
        self.zone_principale.pack(side="right", fill="both", expand=True)

        # ── Robot flottant ──
        self.chat_ouvert = False
        self.fenetre_chat = None
        self._creer_bouton_robot()

        # Charger page livres
        self.page_livres_ref = PageLivres(self.zone_principale)
        self.page_livres_ref.pack(fill="both", expand=True)

    def _nav_btn(self, texte, commande):
        btn = ctk.CTkButton(
            self.sidebar, text=texte, command=commande,
            fg_color="transparent", text_color=BLANC,
            hover_color="#3949AB", anchor="w",
            font=ctk.CTkFont(size=13), height=42, corner_radius=8
        )
        btn.pack(fill="x", padx=15, pady=3)
        return btn

    def _actualiser(self):
        if self.page_livres_ref:
            self.page_livres_ref.charger_livres()

    def _ouvrir_ajouter(self):
        if self.page_livres_ref:
            self.page_livres_ref.popup_ajouter()

    def _ouvrir_modifier(self):
        if self.page_livres_ref:
            self.page_livres_ref.popup_modifier()

    def _ouvrir_supprimer(self):
        if self.page_livres_ref:
            self.page_livres_ref.popup_supprimer()

    def _ouvrir_rechercher(self):
        if self.page_livres_ref:
            self.page_livres_ref.popup_rechercher()

    # ══════════════════════════════════════
    # ROBOT FLOTTANT
    # ══════════════════════════════════════
    def _creer_bouton_robot(self):
        self.btn_robot = ctk.CTkButton(
            self, text="🤖", width=60, height=60,
            corner_radius=30, font=ctk.CTkFont(size=28),
            fg_color=BLEU_FONCE, hover_color=BLEU_MOYEN,
            command=self._toggle_chat
        )
        self.btn_robot.place(relx=1.0, rely=1.0, x=-30, y=-30, anchor="se")

    def _toggle_chat(self):
        if self.chat_ouvert:
            self._fermer_chat()
        else:
            self._ouvrir_chat()

    def _ouvrir_chat(self):
        self.chat_ouvert = True
        self.btn_robot.configure(text="✕")

        self.fenetre_chat = ctk.CTkToplevel(self)
        self.fenetre_chat.title("Assistant IA")
        self.fenetre_chat.geometry("380x520")
        self.fenetre_chat.resizable(False, False)
        self.fenetre_chat.configure(fg_color=BLANC)
        self.fenetre_chat.attributes("-topmost", True)

        x = self.winfo_x() + self.winfo_width()  - 410
        y = self.winfo_y() + self.winfo_height()  - 580
        self.fenetre_chat.geometry(f"+{x}+{y}")
        self.fenetre_chat.protocol("WM_DELETE_WINDOW", self._fermer_chat)

        header = ctk.CTkFrame(self.fenetre_chat, fg_color=BLEU_FONCE,
                               corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(header, text="🤖  Assistant Bibliothèque",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=BLANC).pack(side="left", padx=15, pady=15)
        ctk.CTkLabel(header, text="● En ligne",
                     font=ctk.CTkFont(size=11),
                     text_color="#69F0AE").pack(side="right", padx=15)

        self.zone_msgs = ctk.CTkScrollableFrame(
            self.fenetre_chat, fg_color="#F5F7FA", corner_radius=0)
        self.zone_msgs.pack(fill="both", expand=True)

        saisie = ctk.CTkFrame(self.fenetre_chat, fg_color=BLANC,
                               corner_radius=0, height=70)
        saisie.pack(fill="x", side="bottom")
        saisie.pack_propagate(False)
        ctk.CTkFrame(saisie, height=1, fg_color="#E0E0E0").pack(fill="x")

        self.entry_chat = ctk.CTkEntry(
            saisie, placeholder_text="Écris ta question...",
            height=38, corner_radius=20,
            border_color="#BBDEFB", fg_color="#F5F7FA",
            font=ctk.CTkFont(size=12)
        )
        self.entry_chat.pack(side="left", fill="x", expand=True, padx=10, pady=15)

        ctk.CTkButton(
            saisie, text="➤", width=38, height=38,
            corner_radius=19, fg_color=BLEU_FONCE,
            hover_color=BLEU_MOYEN, font=ctk.CTkFont(size=16),
            command=self._envoyer_chat
        ).pack(side="right", padx=(0, 10), pady=15)

        self.entry_chat.bind("<Return>", lambda e: self._envoyer_chat())
        self._msg_bot("Bonjour ! 👋\nComment puis-je vous aider ?")

    def _fermer_chat(self):
        self.chat_ouvert = False
        self.btn_robot.configure(text="🤖")
        if self.fenetre_chat:
            self.fenetre_chat.destroy()
            self.fenetre_chat = None

    def _msg_bot(self, texte):
        row = ctk.CTkFrame(self.zone_msgs, fg_color="transparent")
        row.pack(fill="x", pady=4, padx=5, anchor="w")
        ctk.CTkLabel(row, text="🤖", font=ctk.CTkFont(size=18)).pack(
            side="left", anchor="s", padx=(0, 5))
        bulle = ctk.CTkFrame(row, fg_color=BLEU_CLAIR, corner_radius=12)
        bulle.pack(side="left", anchor="w")
        ctk.CTkLabel(bulle, text=texte, wraplength=240, justify="left",
                     font=ctk.CTkFont(size=12), text_color=BLEU_FONCE,
                     padx=12, pady=8).pack()

    def _msg_user(self, texte):
        row = ctk.CTkFrame(self.zone_msgs, fg_color="transparent")
        row.pack(fill="x", pady=4, padx=5, anchor="e")
        bulle = ctk.CTkFrame(row, fg_color=BLEU_FONCE, corner_radius=12)
        bulle.pack(side="right", anchor="e")
        ctk.CTkLabel(bulle, text=texte, wraplength=240, justify="right",
                     font=ctk.CTkFont(size=12), text_color=BLANC,
                     padx=12, pady=8).pack()

    def _envoyer_chat(self):
        from chatbot import poser_question
        question = self.entry_chat.get().strip()
        if not question:
            return
        self._msg_user(question)
        self.entry_chat.delete(0, "end")

        chargement = ctk.CTkFrame(self.zone_msgs, fg_color="transparent")
        chargement.pack(fill="x", pady=4, padx=5, anchor="w")
        ctk.CTkLabel(chargement, text="⏳ ...",
                     font=ctk.CTkFont(size=12),
                     text_color=BLEU_MOYEN).pack(side="left", padx=10)
        self.update()

        try:
            reponse = poser_question(question)
            chargement.destroy()
            self._msg_bot(reponse)
        except Exception as e:
            chargement.destroy()
            self._msg_bot(f"❌ Erreur : {str(e)}")