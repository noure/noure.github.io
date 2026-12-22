"""TP 8 (MPSI) : piles et files. Corrigé autonome, vérifié par des assert."""

# ---------- 1. Les structures ----------

class PileVideException(Exception):
    pass


def creer_pile():
    return []


def est_vide(P):
    return len(P) == 0


def empiler(P, x):
    P.append(x)


def depiler(P):
    if est_vide(P):
        raise PileVideException("pile vide")
    return P.pop()


def sommet(P):
    if est_vide(P):
        raise PileVideException("pile vide")
    return P[-1]


def enfiler(F, x):
    F.append(x)


def defiler(F):
    assert len(F) > 0, "file vide"
    return F.pop(0)


def hauteur(P):
    Q, n = creer_pile(), 0
    while not est_vide(P):
        empiler(Q, depiler(P))
        n += 1
    while not est_vide(Q):
        empiler(P, depiler(Q))
    return n


P = [3, 8, 5]
assert hauteur(P) == 3 and P == [3, 8, 5]
try:
    depiler(creer_pile())
    raise AssertionError("une exception était attendue")
except PileVideException:
    pass

# ---------- 2. Parenthésage et calcul ----------

def bien_parenthesee(s):
    ouvre = {")": "(", "]": "[", "}": "{"}
    P = creer_pile()
    for c in s:
        if c in "([{":
            empiler(P, c)
        elif c in ouvre:
            if est_vide(P) or depiler(P) != ouvre[c]:
                return False
    return est_vide(P)


def appariement(s):
    P, couples = creer_pile(), []
    for i, c in enumerate(s):
        if c == "(":
            empiler(P, i)
        elif c == ")":
            if est_vide(P):
                return None
            couples.append((depiler(P), i))
    return couples if est_vide(P) else None


def evalue(expr):
    P = creer_pile()
    try:
        for mot in expr.split():
            if mot in ("+", "-", "*", "/"):
                b, a = depiler(P), depiler(P)
                if mot == "+":
                    empiler(P, a + b)
                elif mot == "-":
                    empiler(P, a - b)
                elif mot == "*":
                    empiler(P, a * b)
                else:
                    empiler(P, a / b)
            else:
                empiler(P, int(mot))
        resultat = depiler(P)
    except PileVideException:
        raise ValueError("expression mal formée")
    if not est_vide(P):
        raise ValueError("expression mal formée")
    return resultat


def vers_postfixe(expr):
    P, sortie = creer_pile(), []
    for mot in expr.split():
        if mot in ("+", "-", "*", "/"):
            empiler(P, mot)
        elif mot == ")":
            sortie.append(depiler(P))
        elif mot != "(":
            sortie.append(mot)
    return " ".join(sortie)


assert bien_parenthesee("{[()]()}") and not bien_parenthesee("([)]")
assert appariement("(()())") == [(1, 2), (3, 4), (0, 5)]
assert appariement("())") is None and appariement("(") is None
assert evalue("1 5 + 6 *") == 36 and evalue("10 4 - 3 /") == 2.0
for faux in ("1 +", "1 2", ""):
    try:
        evalue(faux)
        raise AssertionError("une exception était attendue")
    except ValueError:
        pass
assert vers_postfixe("( ( 1 + 5 ) * 6 )") == "1 5 + 6 *"
assert evalue(vers_postfixe("( 3 + ( 2 * 5 ) )")) == 13

# ---------- 3. Simulation ----------

def deux_guichets(clients):
    F = []
    for c in clients:
        enfiler(F, c)
    libre = [0, 0]
    attentes = []
    while F:
        arrivee, duree = defiler(F)
        g = 0 if libre[0] <= libre[1] else 1
        debut = max(libre[g], arrivee)
        attentes.append(debut - arrivee)
        libre[g] = debut + duree
    return attentes


assert deux_guichets([(0, 4), (1, 3), (2, 1), (3, 2)]) == [0, 0, 2, 1]

print("TP 8 : tous les tests sont passés.")
