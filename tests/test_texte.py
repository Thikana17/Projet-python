
import pytest
from fastapi.testclient import TestClient

from app.erreurs import ErreurTexte
from app.main import app
from app.outils.texte import compter_mots, compter_voyelles, est_palindrome, inverser
from app.reponse import VERSION_API

client = TestClient(app)


def test_est_palindrome_normal():
    assert est_palindrome("radar")
    assert est_palindrome("Kayak")


def test_est_palindrome_limite():
    assert not est_palindrome("python")


def test_est_palindrome_erreur():
    with pytest.raises(ValueError):
        est_palindrome("")
    with pytest.raises(ValueError):
        est_palindrome("   ")


def test_route_palindrome_ok():
    reponse = client.get("/palindrome/radar")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"mot": "radar", "resultat": True},
        "erreur": None,
        "version": VERSION_API,
    }


def test_route_palindrome_erreur_400():
    reponse = client.get("/palindrome/%20")
    assert reponse.status_code == 400
    assert reponse.json() == {
        "resultat": None,
        "erreur": "Le texte ne peut pas être vide",
        "version": VERSION_API,
    }


def test_compter_voyelles_logique():
    assert compter_voyelles("bonjour") == 3
    assert compter_voyelles("HETIC") == 2
    assert compter_voyelles("brrr") == 0


def test_route_voyelles():
    reponse = client.get("/voyelles?texte=python")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"texte": "python", "nombre_voyelles": 2},
        "erreur": None,
        "version": VERSION_API,
    }


def test_route_voyelles_parametre_manquant_400():
    reponse = client.get("/voyelles")
    assert reponse.status_code == 400
    data = reponse.json()
    assert data["resultat"] is None
    assert data["erreur"].startswith("Paramètre invalide : ")
    assert data["version"] == VERSION_API


def test_inverser_logique():
    assert inverser("HETIC") == "CITEH"
    assert inverser("bonjour") == "ruojnob"


def test_route_inverser():
    reponse = client.get("/inverser?texte=python")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"texte_original": "python", "texte_inverse": "nohtyp"},
        "erreur": None,
        "version": VERSION_API,
    }


def test_route_inverser_parametre_manquant_400():
    reponse = client.get("/inverser")
    assert reponse.status_code == 400
    data = reponse.json()
    assert data["resultat"] is None
    assert data["erreur"].startswith("Paramètre invalide : ")
    assert data["version"] == VERSION_API


# --- compter_mots ---
def test_compter_mots_normal():
    assert compter_mots("bonjour tout le monde") == 4
    assert compter_mots("Python FastAPI") == 2


def test_compter_mots_limite():
    assert compter_mots("Python") == 1
    assert compter_mots("  bonjour   les\tamis\n ") == 3


def test_compter_mots_erreur():
    with pytest.raises(ErreurTexte):
        compter_mots("")
    with pytest.raises(ValueError):
        compter_mots("   ")


def test_route_compter_mots_normal():
    reponse = client.get("/compter_mots?texte=bonjour%20le%20monde")
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": {"texte": "bonjour le monde", "nombre_mots": 3},
        "erreur": None,
        "version": VERSION_API,
    }


def test_route_compter_mots_limite():
    reponse = client.get("/compter_mots?texte=%20%20Python%20%20")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["nombre_mots"] == 1


def test_route_compter_mots_erreur_400():
    reponse = client.get("/compter_mots?texte=%20%20")
    assert reponse.status_code == 400
    assert reponse.json() == {
        "resultat": None,
        "erreur": "Le texte ne peut pas être vide",
        "version": VERSION_API,
    }


def test_route_compter_mots_parametre_manquant_400():
    reponse = client.get("/compter_mots")
    assert reponse.status_code == 400
    data = reponse.json()
    assert data["resultat"] is None
    assert data["erreur"].startswith("Paramètre invalide : ")
    assert data["version"] == VERSION_API


def test_route_compter_mots_dans_docs():
    reponse_docs = client.get("/docs")
    assert reponse_docs.status_code == 200
    reponse_openapi = client.get("/openapi.json")
    assert reponse_openapi.status_code == 200
    chemins = reponse_openapi.json()["paths"]
    assert "/compter_mots" in chemins
    assert "get" in chemins["/compter_mots"]