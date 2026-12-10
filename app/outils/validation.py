import re

from app.erreurs import ErreurValidation

EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+$")
TELEPHONE_REGEX = re.compile(r"^(?:0[1-9]\d{8}|\+33[1-9]\d{8})$")


def email_valide(email: str) -> bool:
    """Valide le format d'un e-mail standard."""
    if not EMAIL_REGEX.match(email):
        raise ErreurValidation("Adresse e-mail invalide")
    return True


def mdp_robuste(mdp: str) -> bool:
    """Vérifie la robustesse d'un mot de passe :
    au moins 8 caractères, 1 majuscule, 1 minuscule, 1 chiffre et 1 caractère spécial.
    """
    if len(mdp) < 8:
        raise ErreurValidation("Le mot de passe doit contenir au moins 8 caractères")
    if not any(c.isupper() for c in mdp):
        raise ErreurValidation("Le mot de passe doit contenir au moins une majuscule")
    if not any(c.islower() for c in mdp):
        raise ErreurValidation("Le mot de passe doit contenir au moins une minuscule")
    if not any(c.isdigit() for c in mdp):
        raise ErreurValidation("Le mot de passe doit contenir au moins un chiffre")
    if not any(not c.isalnum() for c in mdp):
        raise ErreurValidation("Le mot de passe doit contenir au moins un caractère spécial")
    return True


def code_postal(cp: str) -> bool:
    """Valide un code postal français (chaîne de 5 chiffres, excluant 00000)."""
    if len(cp) != 5 or not cp.isdigit():
        raise ErreurValidation("Le code postal doit être composé de 5 chiffres")
    if cp == "00000":
        raise ErreurValidation("Le code postal 00000 n'est pas valide")
    return True


def telephone_valide(numero: str) -> bool:
    """Valide un numéro de téléphone français (0[1-9]XXXXXXXX ou +33[1-9]XXXXXXXX)."""
    nettoye = re.sub(r"[\s.-]+", "", numero)
    if not nettoye:
        raise ErreurValidation("Le numéro de téléphone ne peut pas être vide")
    if not TELEPHONE_REGEX.match(nettoye):
        raise ErreurValidation("Numéro de téléphone français invalide")
    return True
