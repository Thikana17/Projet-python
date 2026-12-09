def est_palindrome(mot: str) -> bool:
    if not mot or not mot.strip():
        raise ValueError("Le texte ne peut pas être vide")

    mot_minuscule = mot.strip().lower()
    return mot_minuscule == mot_minuscule[::-1]


def compter_voyelles(texte: str) -> int:
    voyelles = "aeiouyAEIOUY"
    compteur = 0
    for caractere in texte:
        if caractere in voyelles:
            compteur += 1
    return compteur


def inverser(texte: str) -> str:
    return texte[::-1]