"""TP 10 -- Bases de données et SQL : la base d'un cinéma (corrigé)."""
import sqlite3

SCHEMA = """
CREATE TABLE Film(id_film INTEGER PRIMARY KEY, titre TEXT, genre TEXT, duree INTEGER, annee INTEGER);
CREATE TABLE Salle(id_salle INTEGER PRIMARY KEY, nom TEXT, places INTEGER);
CREATE TABLE Seance(id_seance INTEGER PRIMARY KEY, id_film INTEGER REFERENCES Film,
                    id_salle INTEGER REFERENCES Salle, jour TEXT, heure TEXT, prix REAL);
CREATE TABLE Billet(id_seance INTEGER REFERENCES Seance, siege INTEGER, tarif TEXT,
                    PRIMARY KEY(id_seance, siege));
"""

FILMS = [(1, "Atlas", "drame", 104, 2025), (2, "Le Phare", "aventure", 132, 2026),
         (3, "Médina", "documentaire", 78, 2024), (4, "Orbite", "aventure", 141, 2026),
         (5, "Silences", "drame", 95, 2023)]
SALLES = [(1, "Zellige", 120), (2, "Cèdre", 60), (3, "Arganier", 40)]
SEANCES = [(1, 1, 1, "2026-03-01", "18:00", 40.0), (2, 2, 1, "2026-03-01", "21:00", 50.0),
           (3, 4, 2, "2026-03-01", "20:00", 50.0), (4, 2, 2, "2026-03-02", "18:00", 40.0),
           (5, 1, 3, "2026-03-02", "20:00", 30.0), (6, 3, 3, "2026-03-03", "17:00", 30.0),
           (7, 4, 1, "2026-03-03", "21:00", 50.0)]
BILLETS = [(1, 1, "plein"), (1, 2, "reduit"), (1, 3, "plein"),
           (2, 1, "plein"), (2, 2, "plein"), (2, 3, "reduit"), (2, 4, "plein"),
           (3, 1, "reduit"), (3, 2, "plein"),
           (4, 1, "plein"),
           (5, 1, "reduit"), (5, 2, "reduit"),
           (7, 1, "plein"), (7, 2, "plein"), (7, 3, "plein")]


def creer_base():
    """Q1. Crée la base en mémoire et la remplit."""
    con = sqlite3.connect(":memory:")
    cur = con.cursor()
    cur.executescript(SCHEMA)
    cur.executemany("INSERT INTO Film VALUES (?, ?, ?, ?, ?)", FILMS)
    cur.executemany("INSERT INTO Salle VALUES (?, ?, ?)", SALLES)
    cur.executemany("INSERT INTO Seance VALUES (?, ?, ?, ?, ?, ?)", SEANCES)
    cur.executemany("INSERT INTO Billet VALUES (?, ?, ?)", BILLETS)
    con.commit()
    return con


def lignes(con, requete, parametres=()):
    """Exécute une requête et renvoie la liste des n-uplets."""
    return con.execute(requete, parametres).fetchall()


# Q2 : films de plus de 100 minutes, du plus long au plus court
Q2 = "SELECT titre, duree FROM Film WHERE duree > 100 ORDER BY duree DESC"

# Q3 : genres distincts, par ordre alphabétique
Q3 = "SELECT DISTINCT genre FROM Film ORDER BY genre"

# Q4 : séances du 1er mars : heure, titre, salle
Q4 = """SELECT S.heure, F.titre, L.nom
        FROM Seance AS S
        JOIN Film AS F ON F.id_film = S.id_film
        JOIN Salle AS L ON L.id_salle = S.id_salle
        WHERE S.jour = '2026-03-01'
        ORDER BY S.heure"""

# Q5 : nombre de billets et recette de chaque séance ayant vendu un billet
Q5 = """SELECT S.id_seance, COUNT(*) AS billets, SUM(S.prix) AS recette
        FROM Seance AS S JOIN Billet AS B ON B.id_seance = S.id_seance
        GROUP BY S.id_seance
        ORDER BY S.id_seance"""

# Q6 : films dont la recette totale dépasse 200
Q6 = """SELECT F.titre, SUM(S.prix) AS recette
        FROM Film AS F
        JOIN Seance AS S ON S.id_film = F.id_film
        JOIN Billet AS B ON B.id_seance = S.id_seance
        GROUP BY F.id_film
        HAVING SUM(S.prix) > 200
        ORDER BY recette DESC"""

# Q7 : films jamais programmés
Q7 = "SELECT titre FROM Film WHERE id_film NOT IN (SELECT id_film FROM Seance)"

# Q8 : séances sans aucun billet vendu
Q8 = """SELECT id_seance FROM Seance
        EXCEPT
        SELECT id_seance FROM Billet"""

# Q9 : taux de remplissage (en %) de chaque séance, séances vides comprises
Q9 = """SELECT S.id_seance, 100.0 * COALESCE(B.nb, 0) / L.places AS taux
        FROM Seance AS S JOIN Salle AS L ON L.id_salle = S.id_salle
        LEFT JOIN (SELECT id_seance, COUNT(*) AS nb FROM Billet GROUP BY id_seance) AS B
               ON B.id_seance = S.id_seance
        ORDER BY S.id_seance"""

# Q9 bis : même résultat avec les seules constructions du programme
Q9_PROGRAMME = """SELECT S.id_seance, 100.0 * COUNT(*) / L.places AS taux
        FROM Seance AS S
        JOIN Salle AS L ON L.id_salle = S.id_salle
        JOIN Billet AS B ON B.id_seance = S.id_seance
        GROUP BY S.id_seance
        UNION
        SELECT id_seance, 0.0 FROM Seance
        WHERE id_seance NOT IN (SELECT id_seance FROM Billet)
        ORDER BY 1"""

# Q10 : film(s) le(s) plus vu(s)
Q10 = """SELECT F.titre, COUNT(*) AS entrees
         FROM Film AS F
         JOIN Seance AS S ON S.id_film = F.id_film
         JOIN Billet AS B ON B.id_seance = S.id_seance
         GROUP BY F.id_film
         HAVING COUNT(*) = (SELECT MAX(n)
                            FROM (SELECT COUNT(*) AS n
                                  FROM Seance AS S JOIN Billet AS B ON B.id_seance = S.id_seance
                                  GROUP BY S.id_film))"""


def augmenter_soirees(con, supplement):
    """Q11. Ajoute `supplement` au prix des séances à partir de 20 h ; renvoie leur nombre."""
    cur = con.execute("UPDATE Seance SET prix = prix + ? WHERE heure >= '20:00'", (supplement,))
    con.commit()
    return cur.rowcount


def vendre(con, id_seance, siege, tarif):
    """Q12. Vend un billet ; renvoie False si le siège est pris ou n'existe pas."""
    r = lignes(con, """SELECT places FROM Seance AS S JOIN Salle AS L ON L.id_salle = S.id_salle
                       WHERE S.id_seance = ?""", (id_seance,))
    if not r or not 1 <= siege <= r[0][0]:
        return False
    if lignes(con, "SELECT * FROM Billet WHERE id_seance = ? AND siege = ?", (id_seance, siege)):
        return False
    con.execute("INSERT INTO Billet VALUES (?, ?, ?)", (id_seance, siege, tarif))
    con.commit()
    return True


def recette_par_jour(con):
    """Q13. Dictionnaire jour -> recette, calculé en Python à partir d'une seule requête."""
    total = {}
    for jour, prix in lignes(con, """SELECT jour, prix FROM Seance AS S
                                     JOIN Billet AS B ON B.id_seance = S.id_seance"""):
        total[jour] = total.get(jour, 0) + prix
    return total


def tests():
    con = creer_base()
    assert lignes(con, "SELECT COUNT(*) FROM Billet") == [(15,)]
    assert lignes(con, Q2) == [("Orbite", 141), ("Le Phare", 132), ("Atlas", 104)]
    assert lignes(con, Q3) == [("aventure",), ("documentaire",), ("drame",)]
    assert lignes(con, Q4) == [("18:00", "Atlas", "Zellige"), ("20:00", "Orbite", "Cèdre"),
                               ("21:00", "Le Phare", "Zellige")]
    assert lignes(con, Q5) == [(1, 3, 120.0), (2, 4, 200.0), (3, 2, 100.0),
                               (4, 1, 40.0), (5, 2, 60.0), (7, 3, 150.0)]
    assert lignes(con, Q6) == [("Orbite", 250.0), ("Le Phare", 240.0)]
    assert lignes(con, Q7) == [("Silences",)]
    assert lignes(con, Q8) == [(6,)]
    taux = lignes(con, Q9)
    assert taux == lignes(con, Q9_PROGRAMME)
    assert [s for s, _ in taux] == [1, 2, 3, 4, 5, 6, 7]
    assert taux[0][1] == 2.5 and taux[5][1] == 0.0 and taux[6][1] == 2.5
    assert sorted(lignes(con, Q10)) == [("Atlas", 5), ("Le Phare", 5), ("Orbite", 5)]
    assert recette_par_jour(con) == {"2026-03-01": 420.0, "2026-03-02": 100.0,
                                     "2026-03-03": 150.0}
    assert augmenter_soirees(con, 5) == 4
    assert lignes(con, "SELECT SUM(prix) FROM Seance") == [(310.0,)]
    assert vendre(con, 6, 1, "plein") is True
    assert vendre(con, 6, 1, "plein") is False
    assert vendre(con, 6, 41, "plein") is False
    assert vendre(con, 99, 1, "plein") is False
    assert lignes(con, Q8) == []
    con.close()
    print("Tous les tests passent.")


if __name__ == "__main__":
    tests()
