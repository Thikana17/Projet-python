from fastapi.testclient import TestClient

from app.main import app
from app.reponse import VERSION_API

client = TestClient(app)


def test_lot_valide_math():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [0, 3, 5]})
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": [
            {"valeur": 0, "resultat": 1, "erreur": None},
            {"valeur": 3, "resultat": 6, "erreur": None},
            {"valeur": 5, "resultat": 120, "erreur": None},
        ],
        "erreur": None,
        "version": VERSION_API,
    }


def test_lot_valide_conversion():
    reponse = client.post("/lot", json={"operation": "celsius_fahrenheit", "valeurs": [0, 100]})
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": [
            {"valeur": 0, "resultat": 32.0, "erreur": None},
            {"valeur": 100, "resultat": 212.0, "erreur": None},
        ],
        "erreur": None,
        "version": VERSION_API,
    }


def test_lot_valide_texte():
    reponse = client.post("/lot", json={"operation": "inverser", "valeurs": ["python", "api"]})
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": [
            {"valeur": "python", "resultat": "nohtyp", "erreur": None},
            {"valeur": "api", "resultat": "ipa", "erreur": None},
        ],
        "erreur": None,
        "version": VERSION_API,
    }


def test_lot_valide_validation():
    reponse = client.post(
        "/lot",
        json={"operation": "email_valide", "valeurs": ["a@b.fr", "contact@exemple.com"]},
    )
    assert reponse.status_code == 200
    assert reponse.json() == {
        "resultat": [
            {"valeur": "a@b.fr", "resultat": True, "erreur": None},
            {"valeur": "contact@exemple.com", "resultat": True, "erreur": None},
        ],
        "erreur": None,
        "version": VERSION_API,
    }


def test_lot_mixte_avec_valeur_invalide():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5, -1]})
    assert reponse.status_code == 200
    data = reponse.json()
    assert data["erreur"] is None
    assert data["version"] == VERSION_API
    assert data["resultat"][0] == {"valeur": 3, "resultat": 6, "erreur": None}
    assert data["resultat"][1] == {"valeur": 5, "resultat": 120, "erreur": None}
    assert data["resultat"][2]["valeur"] == -1
    assert data["resultat"][2]["resultat"] is None
    assert isinstance(data["resultat"][2]["erreur"], str)
    assert len(data["resultat"][2]["erreur"]) > 0


def test_lot_operation_inconnue():
    reponse = client.post("/lot", json={"operation": "inconnue", "valeurs": [1, 2]})
    assert reponse.status_code == 400
    data = reponse.json()
    assert data["resultat"] is None
    assert "inconnue" in data["erreur"]
    assert data["version"] == VERSION_API


def test_lot_corps_pydantic_invalide():
    reponse = client.post("/lot", json={"operation": "factorielle", "valeurs": "pas_une_liste"})
    assert reponse.status_code == 400
    data = reponse.json()
    assert data["resultat"] is None
    assert isinstance(data["erreur"], str) and len(data["erreur"]) > 0
    assert data["version"] == VERSION_API
