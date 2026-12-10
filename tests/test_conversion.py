from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_celsius_fahrenheit_normal():
    reponse = client.get("/celsius_fahrenheit/0")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["fahrenheit"] == 32.0


def test_celsius_fahrenheit_limite():
    reponse = client.get("/celsius_fahrenheit/-273.15")
    assert reponse.status_code == 200


def test_celsius_fahrenheit_erreur():
    reponse = client.get("/celsius_fahrenheit/-300")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] is not None


def test_km_miles_normal():
    reponse = client.get("/km_miles/10")
    assert reponse.status_code == 200
    assert round(reponse.json()["resultat"]["miles"], 4) == 6.2137


def test_km_miles_limite():
    reponse = client.get("/km_miles/0")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["miles"] == 0.0


def test_km_miles_erreur():
    reponse = client.get("/km_miles/-5")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] is not None


def test_euros_devise_normal():
    reponse = client.get("/euros_devise/10")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["devise"] == 10.5

def test_euros_devise_limite():
    reponse = client.get("/euros_devise/0")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["devise"] == 0.0


def test_euros_devise_erreur():
    reponse = client.get("/euros_devise/-5")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] is not None


def test_kg_livres_normal():
    reponse = client.get("/kg_livres/10")
    assert reponse.status_code == 200
    assert round(reponse.json()["resultat"]["livres"], 4) == 22.0462


def test_kg_livres_limite():
    reponse = client.get("/kg_livres/0")
    assert reponse.status_code == 200
    assert reponse.json()["resultat"]["livres"] == 0.0


def test_kg_livres_erreur():
    reponse = client.get("/kg_livres/-5")
    assert reponse.status_code == 400
    assert reponse.json()["resultat"] is None
    assert reponse.json()["erreur"] is not None