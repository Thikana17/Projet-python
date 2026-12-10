from collections.abc import Callable
from typing import Any

from pydantic import BaseModel

from app.conversion import celsius_fahrenheit, euros_devise, km_miles
from app.erreurs import APIErreurBase
from app.outils.math import est_premier, factorielle
from app.outils.texte import compter_voyelles, est_palindrome, inverser
from app.outils.validation import (
    code_postal,
    email_valide,
    mdp_robuste,
    telephone_valide,
)

OPERATIONS_LOT: dict[str, Callable[[Any], Any]] = {
    "factorielle": factorielle,
    "est_premier": est_premier,
    "celsius_fahrenheit": celsius_fahrenheit,
    "km_miles": km_miles,
    "euros_devise": euros_devise,
    "est_palindrome": est_palindrome,
    "compter_voyelles": compter_voyelles,
    "inverser": inverser,
    "email_valide": email_valide,
    "mdp_robuste": mdp_robuste,
    "code_postal": code_postal,
    "telephone_valide": telephone_valide,
}


class RequeteLot(BaseModel):
    """Corps de requête pour le traitement par lot."""

    operation: str
    valeurs: list[Any]


def traiter_lot(operation: str, valeurs: list[Any]) -> list[dict[str, Any]]:
    """Applique une opération sur une liste de valeurs sans interrompre le lot en cas d'erreur."""
    if operation not in OPERATIONS_LOT:
        raise APIErreurBase(f"Opération inconnue : {operation}")

    fonction = OPERATIONS_LOT[operation]
    resultats: list[dict[str, Any]] = []
    for valeur in valeurs:
        try:
            res = fonction(valeur)
            resultats.append({"valeur": valeur, "resultat": res, "erreur": None})
        except (APIErreurBase, ValueError, TypeError) as e:
            resultats.append({"valeur": valeur, "resultat": None, "erreur": str(e)})
    return resultats
