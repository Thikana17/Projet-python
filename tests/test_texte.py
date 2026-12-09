
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.outils.texte import compter_voyelles, est_palindrome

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
    reponse = client.get("/palindrome?texte=radar")
    assert reponse.status_code == 200


def test_route_palindrome_erreur_400():
    reponse = client.get("/palindrome?texte=")
    assert reponse.status_code == 400


def test_compter_voyelles_logique():
    assert compter_voyelles("bonjour") == 3
    assert compter_voyelles("HETIC") == 2
    assert compter_voyelles("brrr") == 0


def test_route_voyelles():
    reponse = client.get("/voyelles?texte=python")
    assert reponse.status_code == 200
    assert reponse.json() == {"texte": "python", "nombre_voyelles": 2}

