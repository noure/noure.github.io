"""TP 9 (MPSI) : fichiers. Corrigé autonome (fichiers créés dans un dossier temporaire)."""
import os
import tempfile

# ---------- 1. Écrire et relire ----------

def ecrire_lignes(nom, L):
    with open(nom, "w", encoding="utf-8") as f:
        for ligne in L:
            f.write(ligne + "\n")


def lire_lignes(nom):
    with open(nom, encoding="utf-8") as f:
        return [ligne.rstrip("\n") for ligne in f]


def ajouter_ligne(nom, texte):
    with open(nom, "a", encoding="utf-8") as f:
        f.write(texte + "\n")


def taille_par_blocs(nom, n):
    total = 0
    with open(nom, encoding="utf-8") as f:
        bloc = f.read(n)
        while bloc:
            total += len(bloc)
            bloc = f.read(n)
    return total


# ---------- 2. Rechercher et transformer ----------

def grep(nom, motif):
    res = []
    with open(nom, encoding="utf-8") as f:
        for i, ligne in enumerate(f, start=1):
            if motif in ligne:
                res.append((i, ligne.rstrip("\n")))
    return res


def decale(c, k):
    if not ("A" <= c <= "Z"):
        return c
    return chr((ord(c) - ord("A") + k) % 26 + ord("A"))


def chiffre_fichier(source, cible, k):
    with open(source, encoding="utf-8") as f, open(cible, "w", encoding="utf-8") as g:
        for ligne in f:
            g.write("".join(decale(c, k) for c in ligne))


# ---------- 3. Données tabulées ----------

def lire_notes(nom):
    """Renvoie (dictionnaire nom -> (math, phys), nombre de lignes rejetées)."""
    notes, rejets = {}, 0
    with open(nom, encoding="utf-8") as f:
        f.readline()                      # en-tête
        for ligne in f:
            champs = ligne.strip().split(";")
            try:
                eleve, m, p = champs
                notes[eleve] = (float(m), float(p))
            except ValueError:
                rejets += 1
    return notes, rejets


def ecrire_moyennes(notes, nom):
    moyennes = [(eleve, (m + p) / 2) for eleve, (m, p) in notes.items()]
    moyennes.sort(key=lambda couple: couple[1], reverse=True)
    with open(nom, "w", encoding="utf-8") as f:
        for eleve, moy in moyennes:
            f.write(f"{eleve};{moy:.2f}\n")


with tempfile.TemporaryDirectory() as dossier:
    def chemin(nom):
        return os.path.join(dossier, nom)

    a = chemin("a.txt")
    ecrire_lignes(a, ["VENI", "VIDI"])
    ajouter_ligne(a, "VICI")
    assert lire_lignes(a) == ["VENI", "VIDI", "VICI"]
    assert taille_par_blocs(a, 4) == 15 and taille_par_blocs(a, 100) == 15
    assert grep(a, "VI") == [(2, "VIDI"), (3, "VICI")] and grep(a, "Z") == []

    chiffre_fichier(a, chemin("b.txt"), 3)
    assert lire_lignes(chemin("b.txt")) == ["YHQL", "YLGL", "YLFL"]
    chiffre_fichier(chemin("b.txt"), chemin("c.txt"), -3)
    assert lire_lignes(chemin("c.txt")) == lire_lignes(a)

    ecrire_lignes(chemin("notes.csv"),
                  ["nom;math;phys", "Amal;15;13", "", "Badr;abs;16", "Chada;18;14"])
    notes, rejets = lire_notes(chemin("notes.csv"))
    assert notes == {"Amal": (15.0, 13.0), "Chada": (18.0, 14.0)} and rejets == 2
    ecrire_moyennes(notes, chemin("moy.txt"))
    assert lire_lignes(chemin("moy.txt")) == ["Chada;16.00", "Amal;14.00"]

print("TP 9 : tous les tests sont passés.")
