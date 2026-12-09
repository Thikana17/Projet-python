from app.erreurs import (
    APIErreurBase,
    ErreurConversion,
    ErreurTexte,
    NombreNegatifError,
)


def test_instanciation_erreurs():
    erreur = NombreNegatifError()
    assert isinstance(erreur, APIErreurBase)
    assert str(erreur) == "Le nombre doit être positif ou nul."


def test_erreur_texte():
    erreur = ErreurTexte()
    assert isinstance(erreur, APIErreurBase)
    assert str(erreur) == "Erreur liée au traitement du texte."


    def test_erreur_conversion():
    erreur = ErreurConversion("Valeur impossible à convertir.")
    assert isinstance(erreur, APIErreurBase)
    assert isinstance(erreur, ValueError)
    assert str(erreur) == "Valeur impossible à convertir."