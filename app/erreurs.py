class APIErreurBase(ValueError):
    """Classe de base pour les erreurs de l'API."""


class NombreNegatifError(APIErreurBase):
    def __init__(self, message="Le nombre doit être positif ou nul."):
        super().__init__(message)


class ErreurValidation(APIErreurBase, ValueError):
    """Erreur levée lorsqu'une donnée échoue à la validation."""


class ErreurTexte(APIErreurBase):
    def __init__(self, message="Erreur liée au traitement du texte."):
        super().__init__(message)


class ErreurConversion(APIErreurBase, ValueError):
    """Erreur levée lorsqu'une valeur ne peut pas être convertie."""