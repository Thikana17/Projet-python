def est_palindrome(mot: str) -> bool:
<<<<<<< HEAD
    if not mot or not mot.strip():
        raise ValueError("Le texte ne peut pas être vide")
    mot_minuscule = mot.strip().lower()
=======
    if not mot.isalpha():
        raise ValueError("Le texte doit contenir uniquement des lettres, sans espaces ni chiffres.")

    mot_minuscule = mot.lower()
>>>>>>> 3a7d937d8115439200773bdcce2a64e58f31053c
    return mot_minuscule == mot_minuscule[::-1]


def compter_voyelles(texte: str) -> int:
    voyelles = "aeiouyAEIOUY"
    compteur = 0
    for caractere in texte:
        if caractere in voyelles:
            compteur += 1
    return compteur
<<<<<<< HEAD
=======


def inverser(texte: str) -> str:
    return texte[::-1]
>>>>>>> 3a7d937d8115439200773bdcce2a64e58f31053c
