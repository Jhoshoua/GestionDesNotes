import tkinter as tk
from tkinter import ttk, messagebox
import psycopg2

# --- Connexion Supabase (PostgreSQL Cloud) ---  postgresql://postgres:[YOUR_PASSWORD]@db.bdwhjkqbgmeyiquglcnz.supabase.co:5432/postgres
def get_connection():
    return psycopg2.connect(
        host="db.bdwhjkqbgmeyiquglcnz.supabase.co",  
        database="postgres",       
        user="postgres",              
        password="Abdoulaiev98*",       
        port=5432
    )

# --- Fenêtre principale ---
root = tk.Tk()
root.title("Gestionnaire de Notes d'Étudiants")
root.geometry("1000x500")

# --- Variables ---
nom_var = tk.StringVar()
note_var = tk.DoubleVar()
coef_var = tk.DoubleVar()

# --- Fonctions utilitaires ---
def afficher():
    for row in table.get_children():
        table.delete(row)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, note, coefficient FROM Etudiants ORDER BY id")
    for ligne in cursor.fetchall():
        table.insert("", "end", values=(ligne[0], ligne[1], ligne[2], ligne[3]))
    conn.close()

def calculer_moyenne():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT Note, Coefficient FROM Etudiants")
    data = cursor.fetchall()
    conn.close()

    if not data:
        label_moyenne.config(text="Moyenne pondérée : 0.00")
        return

    num = sum(note * coef for note, coef in data)
    den = sum(coef for _, coef in data)
    moyenne = num / den if den else 0
    label_moyenne.config(text=f"Moyenne pondérée : {moyenne:.2f}")

def ajouter():
    nom = nom_var.get()
    note = note_var.get()
    coef = coef_var.get()

    if not nom or coef == 0:
        messagebox.showwarning("Erreur", "Veuillez remplir tous les champs.")
        return

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Etudiants (Nom, Note, Coefficient) VALUES (%s, %s, %s)",
        (nom, note, coef)
    )
    conn.commit()
    conn.close()

    afficher()
    calculer_moyenne()
    nom_var.set("")
    note_var.set(0)
    coef_var.set(0)

def supprimer():
    selection = table.selection()
    if not selection:
        messagebox.showwarning("Erreur", "Sélectionnez une ligne à supprimer.")
        return
    id_ligne = table.item(selection)["values"][0]
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Etudiants WHERE Id=%s", (id_ligne,))
    conn.commit()
    conn.close()
    afficher()
    calculer_moyenne()

def remplir_champs(event):
    selection = table.selection()
    if not selection:
        return
    item = table.item(selection)
    values = item["values"]
    nom_var.set(values[1])
    note_var.set(values[2])
    coef_var.set(values[3])

def modifier():
    selection = table.selection()
    if not selection:
        messagebox.showwarning("Erreur", "Sélectionnez une ligne à modifier.")
        return

    id_ligne = table.item(selection)["values"][0]
    nom = nom_var.get()
    note = note_var.get()
    coef = coef_var.get()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE Etudiants SET Nom=%s, Note=%s, Coefficient=%s WHERE Id=%s",
        (nom, note, coef, id_ligne)
    )
    conn.commit()
    conn.close()
    afficher()
    calculer_moyenne()
    messagebox.showinfo("Succès", "Les informations ont été modifiées avec succès.")

# --- Bouton d'aide ---
def afficher_aide():
    texte_aide = (
        "Gestionnaire de Notes d'Étudiants\n\n"
        "- Ajouter : remplir Nom, Note, Coefficient puis cliquer Ajouter\n"
        "- Modifier : sélectionner une ligne, changer les valeurs puis cliquer Modifier\n"
        "- Supprimer : sélectionner une ligne puis cliquer Supprimer\n"
        "- Moyenne pondérée mise à jour automatiquement\n"
        "- Coefficient doit être supérieur à 0\n"
        "Assurez vous bien que la connexion Internet est bien Etablir \n"
    )
    messagebox.showinfo("Aide", texte_aide)

# --- Interface graphique ---
frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=10)

tk.Label(frame_inputs, text="Nom:").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(frame_inputs, textvariable=nom_var, width=25).grid(row=0, column=1)
tk.Label(frame_inputs, text="Note:").grid(row=1, column=0, padx=5, pady=5)
tk.Entry(frame_inputs, textvariable=note_var, width=25).grid(row=1, column=1)
tk.Label(frame_inputs, text="Coefficient:").grid(row=2, column=0, padx=5, pady=5)
tk.Entry(frame_inputs, textvariable=coef_var, width=25).grid(row=2, column=1)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

tk.Button(frame_buttons, text="Ajouter", width=12, command=ajouter).grid(row=0, column=0, padx=5)
tk.Button(frame_buttons, text="Modifier", width=12, command=modifier).grid(row=0, column=1, padx=5)
tk.Button(frame_buttons, text="Supprimer", width=12, command=supprimer).grid(row=0, column=2, padx=5)
tk.Button(frame_buttons, text="Aide?", width=12, command=afficher_aide).grid(row=0, column=3, padx=5)

# --- Tableau ---
table = ttk.Treeview(root, columns=("Id", "Nom", "Note", "Coef"), show="headings", height=10)
for col, titre in zip(("Id", "Nom", "Note", "Coef"), ("ID", "Nom", "Note", "Coef")):
    table.heading(col, text=titre)
    table.column(col, anchor="center", width=120)
table.pack(pady=10, fill="x")
table.bind("<<TreeviewSelect>>", remplir_champs)

# --- Label de moyenne ---
label_moyenne = tk.Label(root, text="Moyenne pondérée : 0.00", font=("Arial", 12, "bold"))
label_moyenne.pack(pady=10)

# --- Chargement initial ---
afficher()
calculer_moyenne()

root.mainloop()
