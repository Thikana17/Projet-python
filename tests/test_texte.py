
import pytest
from fastapi.testclient import TestClient

from app.main import app
<<<<<<< HEAD
from app.outils.texte import compter_voyelles, est_palindrome
=======
from app.outils.texte import compter_voyelles, inverser
>>>>>>> 3a7d937d8115439200773bdcce2a64e58f31053c

client = TestClient(app)


<<<<<<< HEAD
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
    assert reponse.json() == {"mot": "radar", "resultat": True}


def test_route_palindrome_erreur_400():
    reponse = client.get("/palindrome/%20")
    assert reponse.status_code == 400


=======
>>>>>>> 3a7d937d8115439200773bdcce2a64e58f31053c
def test_compter_voyelles_logique():
    assert compter_voyelles("bonjour") == 3
    assert compter_voyelles("HETIC") == 2
    assert compter_voyelles("brrr") == 0


def test_route_voyelles():
    reponse = client.get("/voyelles?texte=python")
    assert reponse.status_code == 200
    assert reponse.json() == {"texte": "python", "nombre_voyelles": 2}


def test_inverser_logique():
    assert inverser("HETIC") == "CITEH"
    assert inverser("bonjour") == "ruojnob"


def test_route_inverser():
    reponse = client.get("/inverser?texte=python")
    assert reponse.status_code == 200
    assert reponse.json() == {"texte_original": "python", "texte_inverse": "nohtyp"}