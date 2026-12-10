from typing import Any

from fastapi.responses import JSONResponse
from pydantic import BaseModel

VERSION_API = "1.1.0"


class ReponseAPI(BaseModel):
    """Modèle standard de réponse de l'API."""

    resultat: Any = None
    erreur: str | None = None
    version: str = VERSION_API


def reponse_succes(resultat: Any) -> dict[str, Any]:
    """Construit une réponse de succès au format commun."""
    return ReponseAPI(resultat=resultat, erreur=None, version=VERSION_API).model_dump()


def reponse_erreur(message: str, status_code: int = 400) -> JSONResponse:
    """Construit une réponse d'erreur HTTP au format commun."""
    contenu = ReponseAPI(resultat=None, erreur=message, version=VERSION_API).model_dump()
    return JSONResponse(status_code=status_code, content=contenu)
