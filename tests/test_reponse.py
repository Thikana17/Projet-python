import json

from app.reponse import VERSION_API, ReponseAPI, reponse_erreur, reponse_succes


def test_reponse_api_modele():
    modele = ReponseAPI(resultat={"ok": True})
    assert modele.resultat == {"ok": True}
    assert modele.erreur is None
    assert modele.version == VERSION_API


def test_reponse_succes():
    assert reponse_succes({"valeur": 42}) == {
        "resultat": {"valeur": 42},
        "erreur": None,
        "version": VERSION_API,
    }


def test_reponse_erreur_defaut():
    reponse = reponse_erreur("Entrée invalide")
    assert reponse.status_code == 400
    assert json.loads(reponse.body) == {
        "resultat": None,
        "erreur": "Entrée invalide",
        "version": VERSION_API,
    }


def test_reponse_erreur_statut_personnalise():
    reponse = reponse_erreur("Non trouvé", status_code=404)
    assert reponse.status_code == 404
    assert json.loads(reponse.body) == {
        "resultat": None,
        "erreur": "Non trouvé",
        "version": VERSION_API,
    }
