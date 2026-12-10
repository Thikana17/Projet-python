import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.math import est_premier, ppcm
from app.reponse import VERSION_API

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
    assert r.json() == {"resultat": {"n": 17, "est_premier": True}, "erreur": None, "version": VERSION_API}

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
    assert r.json() == {"resultat": {"a": 12, "b": 18, "pgcd": 6}, "erreur": None, "version": VERSION_API}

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
    assert r.json() == {"resultat": {"n": 5, "factorielle": 120}, "erreur": None, "version": VERSION_API}

def test_route_factorielle_negative():
    assert client.get("/factorielle/-1").status_code == 400

# --- ppcm ---
def test_ppcm_normal():
    assert ppcm(4, 6) == 12


def test_ppcm_limites():
    assert ppcm(0, 5) == 0
    assert ppcm(7, 7) == 7
    assert ppcm(1, 9) == 9


def test_ppcm_negatif():
    with pytest.raises(ValueError):
        ppcm(-4, 6)


def test_route_ppcm_normal():
    r = client.get("/ppcm/4/6")
    assert r.status_code == 200
    assert r.json() == {
        "resultat": {"a": 4, "b": 6, "ppcm": 12},
        "erreur": None,
        "version": VERSION_API,
    }


def test_route_ppcm_limite_zero():
    r = client.get("/ppcm/0/5")
    assert r.status_code == 200
    assert r.json()["resultat"]["ppcm"] == 0


def test_route_ppcm_negatif():
    r = client.get("/ppcm/-4/6")
    assert r.status_code == 400
    assert r.json() == {
        "resultat": None,
        "erreur": "a et b doivent être positifs",
        "version": VERSION_API,
    }