from app.erreurs import ErreurConversion


def celsius_fahrenheit(celsius: float) -> float:
    if celsius < -273.15:
        raise ErreurConversion("La température ne peut pas être sous le zéro absolu (-273.15).")
    return (celsius * 9 / 5) + 32


def km_miles(km: float) -> float:
    if km < 0:
        raise ErreurConversion("La distance en kilomètres ne peut pas être négative.")
    return km * 0.621371


def euros_devise(euros: float) -> float:
    if euros < 0:
        raise ErreurConversion("Le montant en euros ne peut pas être négatif.")
    return euros * 1.05


def kg_livres(kg: float) -> float:
    if kg < 0:
        raise ErreurConversion("Le poids en kilogrammes ne peut pas être négatif.")
    return kg * 2.20462
