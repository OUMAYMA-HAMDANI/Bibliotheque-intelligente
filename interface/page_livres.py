import customtkinter as ctk
from crud import ajouter_livre, afficher_livres, modifier_livre, supprimer_livre, rechercher_livres

BLEU_FONCE = "#1a237e"
BLEU_MOYEN = "#1565C0"
BLEU_CLAIR = "#E3F2FD"
BLANC      = "#FFFFFF"
GRIS_CLAIR = "#F5F7FA"
VERT       = "#2E7D32"
ORANGE     = "#E65100"
ROUGE      = "#C62828"


class PageLivres(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=GRIS_CLAIR, corner_radius=0)

        # ── En-tête ──
        header = ctk.CTkFrame(self, fg_color=BLANC, corner_radius=12,
                               border_width=1, border_color="#E0E0E0")
        header.pack(fill="x", padx=25, pady=(20, 10))

        ctk.CTkLabel(header, text="📖  Gestion des Livres",
                     font=ctk.CTkFont(size=22, weight="bold"),
                     text_color=BLEU_FONCE).pack(side="left", padx=20, pady=15)

        self.label_message = ctk.CTkLabel(header, text="",
                                           font=ctk.CTkFont(size=13),
                                           text_color=BLEU_MOYEN)
        self.label_message.pack(side="right", padx=20)

        # ── Stats rapides ──
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.pack(fill="x", padx=25, pady=(0, 10))

        self.stat_total     = self._stat_card(self.stats_frame, "📚 Total", "0", "#1565C0")
        self.stat_dispo     = self._stat_card(self.stats_frame, "✅ Disponibles", "0", "#2E7D32")
        self.stat_emprunte  = self._stat_card(self.stats_frame, "📤 Empruntés", "0", "#E65100")
        self.stat_reserve   = self._stat_card(self.stats_frame, "🔖 Réservés", "0", "#6A1B9A")

        # ── Tableau ──
        tableau_frame = ctk.CTkFrame(self, fg_color=BLANC, corner_radius=12,
                                     border_width=1, border_color="#E0E0E0")
        tableau_frame.pack(fill="both", expand=True, padx=25, pady=(0, 20))

        # En-têtes tableau
        header_row = ctk.CTkFrame(tableau_frame, fg_color=BLEU_FONCE, corner_radius=8)
        header_row.pack(fill="x", padx=10, pady=(10, 0))

        for titre, largeur in [("ID", 60), ("Titre", 200), ("Auteur", 150),
                                ("Catégorie", 120), ("Année", 80),
                                ("Quantité", 80), ("Statut", 110)]:
            ctk.CTkLabel(header_row, text=titre, width=largeur,
                         font=ctk.CTkFont(size=12, weight="bold"),
                         text_color=BLANC).pack(side="left", padx=5, pady=8)

        self.frame_tableau = ctk.CTkScrollableFrame(
            tableau_frame, fg_color="transparent", corner_radius=0)
        self.frame_tableau.pack(fill="both", expand=True, padx=10, pady=5)

        self.id_selectionne = None
        self.charger_livres()

    def _stat_card(self, parent, label, valeur, couleur):
        card = ctk.CTkFrame(parent, fg_color=BLANC, corner_radius=10,
                            border_width=1, border_color="#E0E0E0")
        card.pack(side="left", expand=True, fill="x", padx=5)
        ctk.CTkLabel(card, text=label, font=ctk.CTkFont(size=11),
                     text_color="#607D8B").pack(pady=(10, 2))
        lbl = ctk.CTkLabel(card, text=valeur,
                           font=ctk.CTkFont(size=24, weight="bold"),
                           text_color=couleur)
        lbl.pack(pady=(0, 10))
        return lbl

    def charger_livres(self, livres=None):
        for w in self.frame_tableau.winfo_children():
            w.destroy()

        if livres is None:
            livres = afficher_livres()

        # Mise à jour stats
        total     = len(livres)
        dispo     = sum(1 for l in livres if l["statut"] == "disponible")
        emprunte  = sum(1 for l in livres if l["statut"] == "emprunté")
        reserve   = sum(1 for l in livres if l["statut"] == "réservé")

        self.stat_total.configure(text=str(total))
        self.stat_dispo.configure(text=str(dispo))
        self.stat_emprunte.configure(text=str(emprunte))
        self.stat_reserve.configure(text=str(reserve))

        couleurs_statut = {
            "disponible": "#E8F5E9",
            "emprunté":   "#FFF3E0",
            "réservé":    "#EDE7F6"
        }

        for i, livre in enumerate(livres):
            bg = BLANC if i % 2 == 0 else "#F8FAFF"
            row = ctk.CTkFrame(self.frame_tableau, fg_color=bg,
                               corner_radius=6, height=38)
            row.pack(fill="x", pady=1)
            row.pack_propagate(False)

            for valeur, largeur in [
                (str(livre["id_livre"]), 60),
                (livre["titre"], 200),
                (livre["auteur"], 150),
                (livre["categorie"], 120),
                (str(livre["annee_publication"]), 80),
                (str(livre["quantite_disponible"]), 80),
            ]:
                ctk.CTkButton(
                    row, text=valeur, width=largeur, height=36,
                    fg_color="transparent", text_color="#37474F",
                    hover_color="#E3F2FD", font=ctk.CTkFont(size=12),
                    anchor="center",
                    command=lambda l=livre: self._selectionner(l)
                ).pack(side="left", padx=2)

            badge_bg = couleurs_statut.get(livre["statut"], "#F5F5F5")
            ctk.CTkLabel(row, text=livre["statut"], width=110,
                         fg_color=badge_bg, corner_radius=6,
                         font=ctk.CTkFont(size=11, weight="bold"),
                         text_color="#37474F").pack(side="left", padx=5)

    def _selectionner(self, livre):
        self.id_selectionne = livre
        self.label_message.configure(
            text=f"📌 Sélectionné : {livre['titre']}", text_color=BLEU_MOYEN)

    # ══════════════════════════════════════
    # POPUP AJOUTER
    # ══════════════════════════════════════
    def popup_ajouter(self):
        win = self._creer_popup("➕ Ajouter un livre", "500x420")
        champs = self._formulaire(win)

        def confirmer():
            try:
                ajouter_livre(
                    champs["titre"].get(), champs["auteur"].get(),
                    champs["categorie"].get(), int(champs["annee"].get()),
                    int(champs["quantite"].get()), champs["statut"].get()
                )
                self.charger_livres()
                self.label_message.configure(text="✅ Livre ajouté !", text_color=VERT)
                win.destroy()
            except Exception as e:
                self.label_message.configure(text=f"⚠️ {e}", text_color=ROUGE)

        self._boutons_popup(win, confirmer, win.destroy, VERT, "➕ Ajouter")

    # ══════════════════════════════════════
    # POPUP MODIFIER
    # ══════════════════════════════════════
    def popup_modifier(self):
        if not self.id_selectionne:
            self._popup_message("⚠️ Clique d'abord sur un livre dans le tableau !")
            return

        livre = self.id_selectionne
        win = self._creer_popup("✏️ Modifier un livre", "500x420")
        champs = self._formulaire(win, livre)

        def confirmer():
            try:
                modifier_livre(
                    livre["id_livre"],
                    champs["titre"].get(), champs["auteur"].get(),
                    champs["categorie"].get(), int(champs["annee"].get()),
                    int(champs["quantite"].get()), champs["statut"].get()
                )
                self.charger_livres()
                self.label_message.configure(text="✅ Livre modifié !", text_color=VERT)
                win.destroy()
            except Exception as e:
                self.label_message.configure(text=f"⚠️ {e}", text_color=ROUGE)

        self._boutons_popup(win, confirmer, win.destroy, ORANGE, "✏️ Modifier")

    # ══════════════════════════════════════
    # POPUP SUPPRIMER
    # ══════════════════════════════════════
    def popup_supprimer(self):
        if not self.id_selectionne:
            self._popup_message("⚠️ Clique d'abord sur un livre dans le tableau !")
            return

        livre = self.id_selectionne
        win = self._creer_popup("🗑️ Supprimer un livre", "450x320")

        ctk.CTkLabel(win, text=f"Supprimer ce livre ?",
                     font=ctk.CTkFont(size=14, weight="bold"),
                     text_color=BLEU_FONCE).pack(pady=(20, 5))
        ctk.CTkLabel(win, text=f"« {livre['titre']} »",
                     font=ctk.CTkFont(size=13),
                     text_color=ROUGE).pack(pady=5)
        ctk.CTkLabel(win, text="Cette action est irréversible !",
                     font=ctk.CTkFont(size=11),
                     text_color="#607D8B").pack(pady=5)

        def confirmer():
            supprimer_livre(livre["id_livre"])
            self.id_selectionne = None
            self.charger_livres()
            self.label_message.configure(text="✅ Livre supprimé !", text_color=VERT)
            win.destroy()

        self._boutons_popup(win, confirmer, win.destroy, ROUGE, "🗑️ Supprimer")

    # ══════════════════════════════════════
    # POPUP RECHERCHER
    # ══════════════════════════════════════
    def popup_rechercher(self):
        win = self._creer_popup("🔍 Rechercher un livre", "450x320")

        ctk.CTkLabel(win, text="Mot clé de recherche :",
                     font=ctk.CTkFont(size=13),
                     text_color=BLEU_FONCE).pack(pady=(20, 5))

        entry = ctk.CTkEntry(win, width=300, height=38,
                             placeholder_text="Titre, auteur ou ID...",
                             corner_radius=8)
        entry.pack(pady=10)

        def confirmer():
            mot = entry.get().strip()
            if not mot:
                return
            resultats = rechercher_livres(mot)
            self.charger_livres(resultats)
            self.label_message.configure(
                text=f"🔍 {len(resultats)} résultat(s) pour « {mot} »",
                text_color=BLEU_MOYEN)
            win.destroy()

        entry.bind("<Return>", lambda e: confirmer())
        self._boutons_popup(win, confirmer, win.destroy, BLEU_MOYEN, "🔍 Rechercher")

    # ══════════════════════════════════════
    # HELPERS
    # ══════════════════════════════════════
    def _creer_popup(self, titre, taille):
        win = ctk.CTkToplevel(self)
        win.title(titre)
        win.geometry(taille)
        win.resizable(False, False)
        win.configure(fg_color=BLANC)
        win.attributes("-topmost", True)
        win.grab_set()

        # Centrer la popup
        self.update_idletasks()
        x = self.winfo_rootx() + self.winfo_width()  // 2 - int(taille.split("x")[0]) // 2
        y = self.winfo_rooty() + self.winfo_height()  // 2 - int(taille.split("x")[1]) // 2
        win.geometry(f"+{x}+{y}")

        ctk.CTkLabel(win, text=titre,
                     font=ctk.CTkFont(size=16, weight="bold"),
                     text_color=BLEU_FONCE).pack(pady=(15, 10))
        return win

    def _formulaire(self, win, livre=None):
        frame = ctk.CTkFrame(win, fg_color=GRIS_CLAIR, corner_radius=10)
        frame.pack(fill="x", padx=20, pady=5)

        def champ(label, row, col, valeur="", width=180):
            ctk.CTkLabel(frame, text=label, font=ctk.CTkFont(size=12),
                         text_color="#607D8B").grid(row=row*2, column=col,
                                                     sticky="w", padx=10, pady=(6,1))
            e = ctk.CTkEntry(frame, width=width, height=35, corner_radius=8)
            e.grid(row=row*2+1, column=col, padx=10, pady=(0,4))
            if valeur:
                e.insert(0, str(valeur))
            return e

        champs = {
            "titre":    champ("Titre",    0, 0, livre["titre"]    if livre else ""),
            "auteur":   champ("Auteur",   0, 1, livre["auteur"]   if livre else ""),
            "categorie":champ("Catégorie",1, 0, livre["categorie"] if livre else ""),
            "annee":    champ("Année",    1, 1, livre["annee_publication"] if livre else "", 180),
            "quantite": champ("Quantité", 2, 0, livre["quantite_disponible"] if livre else "", 180),
        }

        ctk.CTkLabel(frame, text="Statut", font=ctk.CTkFont(size=12),
                     text_color="#607D8B").grid(row=4, column=1, sticky="w", padx=10, pady=(6,1))
        combo = ctk.CTkComboBox(frame, values=["disponible", "emprunté", "réservé"],
                                width=180, height=35, corner_radius=8)
        combo.grid(row=5, column=1, padx=10, pady=(0,4))
        if livre:
            combo.set(livre["statut"])
        champs["statut"] = combo

        return champs

    def _boutons_popup(self, win, confirmer, annuler, couleur, texte):
        frame = ctk.CTkFrame(win, fg_color="transparent")
        frame.pack(pady=15)
        ctk.CTkButton(frame, text=texte, command=confirmer,
                      fg_color=couleur, height=38, width=150,
                      corner_radius=8,
                      font=ctk.CTkFont(size=13, weight="bold")).pack(side="left", padx=10)
        ctk.CTkButton(frame, text="Annuler", command=annuler,
                      fg_color="#90A4AE", height=38, width=100,
                      corner_radius=8).pack(side="left", padx=5)

    def _popup_message(self, message):
        win = ctk.CTkToplevel(self)
        win.title("Info")
        win.geometry("350x150")
        win.configure(fg_color=BLANC)
        win.attributes("-topmost", True)
        win.grab_set()
        ctk.CTkLabel(win, text=message, font=ctk.CTkFont(size=13),
                     text_color=ROUGE, wraplength=300).pack(pady=30)
        ctk.CTkButton(win, text="OK", command=win.destroy,
                      width=100, fg_color=BLEU_MOYEN).pack()