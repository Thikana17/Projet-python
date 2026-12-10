from app.erreurs import APIErreurBase, NombreNegatifError


def pgcd(a: int, b: int) -> int:
    """Renvoie le plus grand commun diviseur de a et b (a, b >= 0)."""
    if a < 0 or b < 0:
        raise NombreNegatifError("a et b doivent être positifs")
    if a == 0 and b == 0:
        raise APIErreurBase("a et b ne peuvent pas être tous les deux nuls")
    while b:
        a, b = b, a % b
    return a
def factorielle(n: int) -> int:
    """Renvoie n! (n doit etre >= 0)."""
    if n < 0:
        raise NombreNegatifError("n doit être positif")
    resultat = 1
    for i in range(2, n + 1):
        resultat *= i
    return resultat

def est_premier(n: int) -> bool:
    """Renvoie True si n est un nombre premier (n doit etre >= 0)."""
    if n < 0:
        raise NombreNegatifError("n doit être positif")
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def ppcm(a: int, b: int) -> int:
    """Renvoie le plus petit commun multiple de a et b (a, b >= 0)."""
    if a < 0 or b < 0:
        raise NombreNegatifError("a et b doivent être positifs")
    if a == 0 or b == 0:
        return 0
    return a * b // pgcd(a, b)