from app.erreurs import APIErreurBase, ErreurTexte, NombreNegatifError


def test_instanciation_erreurs():
    erreur = NombreNegatifError()
    assert isinstance(erreur, APIErreurBase)
    assert str(erreur) == "Le nombre doit être positif ou nul."


def test_erreur_texte():
    erreur = ErreurTexte()
    assert isinstance(erreur, APIErreurBase)
    assert str(erreur) == "Erreur liée au traitement du texte."