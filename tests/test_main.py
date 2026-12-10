from fastapi.testclient import TestClient

from app.main import app
from app.reponse import VERSION_API

client = TestClient(app)

def test_route_sante():
    r = client.get("/sante")
    assert r.status_code == 200
    assert r.json() == {
        "resultat": {"statut": "API active"},
        "erreur": None,
        "version": VERSION_API,
    }


def test_route_inexistante_404():
    r = client.get("/route_inexistante")
    assert r.status_code == 404
    data = r.json()
    assert data["resultat"] is None
    assert isinstance(data["erreur"], str) and len(data["erreur"]) > 0
    assert data["version"] == VERSION_API


def test_parametre_invalide_400():
    r = client.get("/factorielle/abc")
    assert r.status_code == 400
    data = r.json()
    assert data["resultat"] is None
    assert data["erreur"].startswith("Paramètre invalide : ")
    assert data["version"] == VERSION_API