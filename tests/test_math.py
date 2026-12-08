import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.math import est_premier

client = TestClient(app)

def test_est_premier_17():
    assert est_premier(17) is True

def test_est_premier_limites():
    assert est_premier(0) is False
    assert est_premier(1) is False
    assert est_premier(2) is True

def test_est_premier_negatif():
    with pytest.raises(ValueError):
        est_premier(-3)

def test_route_est_premier():
    r = client.get("/est_premier/17")
    assert r.status_code == 200
    assert r.json()["resultat"] is True

def test_route_est_premier_negatif():
    assert client.get("/est_premier/-3").status_code == 400
from app.outils.math import pgcd

client = TestClient(app)

def test_pgcd_12_18():
    assert pgcd(12, 18) == 6

def test_pgcd_avec_zero():
    assert pgcd(0, 5) == 5

def test_pgcd_negatif():
    with pytest.raises(ValueError):
        pgcd(-4, 6)

def test_pgcd_zero_zero():
    with pytest.raises(ValueError):
        pgcd(0, 0)

def test_route_pgcd():
    r = client.get("/pgcd/12/18")
    assert r.status_code == 200
    assert r.json()["resultat"] == 6

def test_route_pgcd_negatif():
    assert client.get("/pgcd/-4/6").status_code == 400
from app.outils.math import factorielle

client = TestClient(app)

# --- factorielle ---
def test_factorielle_de_5():
    assert factorielle(5) == 120

def test_factorielle_de_0():
    assert factorielle(0) == 1

def test_factorielle_negative():
    with pytest.raises(ValueError):
        factorielle(-1)

def test_route_factorielle():
    r = client.get("/factorielle/5")
    assert r.status_code == 200
    assert r.json()["resultat"] == 120

def test_route_factorielle_negative():
    assert client.get("/factorielle/-1").status_code == 400
