# Mini API Python — v1.1.0

[![CI](https://github.com/Thikana17/Projet-python/actions/workflows/ci.yml/badge.svg)](https://github.com/Thikana17/Projet-python/actions/workflows/ci.yml)

Une API REST modulaire et testée construite avec FastAPI (**version `1.1.0`**) offrant un ensemble d'outils mathématiques, de traitement de texte, de conversion, de validation de données et de traitement par lot.

---

## Sommaire
- [Installation](#1-installation)
- [Lancement](#2-lancement)
- [Utilisation & Endpoints](#3-utilisation--endpoints)
- [Tests et Qualité](#4-tests-et-qualité)
- [Contribuer](#5-contribuer)
- [Équipe](#6-équipe)
- [Licence](#licence)

---

## 1. Installation

### Prérequis
- Python 3.12+ (ou supérieur)
- Git

### Cloner le dépôt et installer les dépendances
```bash
git clone https://github.com/Thikana17/Projet-python.git
cd Projet-python
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## 2. Lancement

### En local avec Uvicorn
```bash
uvicorn app.main:app --reload
```
L'API est accessible sur `http://localhost:8000`.  
La documentation interactive Swagger est disponible sur `http://localhost:8000/docs`.

### Avec Docker
```bash
# Construction de l'image
docker build -t mini-api .

# Exécution du conteneur
docker run -p 8000:8000 mini-api
```

---

## 3. Utilisation & Endpoints

### Format de réponse commun (`v1.1.0`)
Toutes les routes (y compris les erreurs `400`, `404` et les paramètres invalides) renvoient une enveloppe JSON uniforme définie dans `app/reponse.py` :

- **Succès (`200`) :**
  ```json
  {"resultat": ..., "erreur": null, "version": "1.1.0"}
  ```
- **Erreur (`400`, `404`, paramètres invalides) :**
  ```json
  {"resultat": null, "erreur": "Message d'erreur explicite", "version": "1.1.0"}
  ```

### Général
- **Santé de l'API (`GET /sante`) :**
  ```bash
  curl http://localhost:8000/sante
  # Réponse 200: {"resultat": {"statut": "API active"}, "erreur": null, "version": "1.1.0"}
  ```
- **Traitement par lot (`POST /lot`) :**  
  Applique une opération sur une liste de valeurs sans interrompre le lot en cas d'erreur sur un élément.  
  Opérations disponibles :
  - **Mathématiques :** `factorielle`, `est_premier`, `ppcm` (chaque élément doit être une paire `[a, b]`)
  - **Conversion :** `celsius_fahrenheit`, `km_miles`, `euros_devise`, `kg_livres`
  - **Texte :** `est_palindrome`, `compter_voyelles`, `compter_mots`, `inverser`
  - **Validation :** `email_valide`, `mdp_robuste`, `code_postal`, `telephone_valide`

  Exemple avec gestion d'erreur par élément :
  ```bash
  curl -X POST http://localhost:8000/lot \
    -H "Content-Type: application/json" \
    -d '{"operation": "kg_livres", "valeurs": [10, -2, 5]}'
  ```
  Réponse `200` :
  ```json
  {
    "resultat": [
      {"valeur": 10, "resultat": 22.0462, "erreur": null},
      {"valeur": -2, "resultat": null, "erreur": "Le poids en kilogrammes ne peut pas être négatif."},
      {"valeur": 5, "resultat": 11.0231, "erreur": null}
    ],
    "erreur": null,
    "version": "1.1.0"
  }
  ```

  Exemple avec `ppcm` (paires `[a, b]`) :
  ```bash
  curl -X POST http://localhost:8000/lot \
    -H "Content-Type: application/json" \
    -d '{"operation": "ppcm", "valeurs": [[12, 18], [4, 6]]}'
  ```
  Réponse `200` :
  ```json
  {
    "resultat": [
      {"valeur": [12, 18], "resultat": 36, "erreur": null},
      {"valeur": [4, 6], "resultat": 12, "erreur": null}
    ],
    "erreur": null,
    "version": "1.1.0"
  }
  ```

### Module Validation
- **Validation d'adresse e-mail (`GET /validation/email/{email}`) :**
  ```bash
  curl http://localhost:8000/validation/email/contact@exemple.fr
  # Réponse 200: {"resultat": {"email": "contact@exemple.fr", "valide": true}, "erreur": null, "version": "1.1.0"}
  ```
- **Validation de robustesse de mot de passe (`GET /validation/mdp/{mdp}`) :**
  ```bash
  curl http://localhost:8000/validation/mdp/Secr3t!Pass
  # Réponse 200: {"resultat": {"mdp": "Secr3t!Pass", "valide": true}, "erreur": null, "version": "1.1.0"}
  ```
- **Validation de code postal (`GET /validation/code-postal/{cp}`) :**
  ```bash
  curl http://localhost:8000/validation/code-postal/75001
  # Réponse 200: {"resultat": {"cp": "75001", "valide": true}, "erreur": null, "version": "1.1.0"}
  ```
- **Validation de téléphone français (`GET /validation/telephone/{numero}`) :**  
  Accepte le format français `0[1-9]XXXXXXXX` ou `+33[1-9]XXXXXXXX` (les séparateurs espaces, tirets et points sont tolérés).
  ```bash
  curl http://localhost:8000/validation/telephone/0612345678
  # Réponse 200: {"resultat": {"numero": "0612345678", "valide": true}, "erreur": null, "version": "1.1.0"}
  ```

### Module Mathématiques
- **Factorielle (`GET /factorielle/{n}`) :**
  ```bash
  curl http://localhost:8000/factorielle/5
  # Réponse 200: {"resultat": {"n": 5, "factorielle": 120}, "erreur": null, "version": "1.1.0"}
  ```
- **PGCD (`GET /pgcd/{a}/{b}`) :**
  ```bash
  curl http://localhost:8000/pgcd/48/18
  # Réponse 200: {"resultat": {"a": 48, "b": 18, "pgcd": 6}, "erreur": null, "version": "1.1.0"}
  ```
- **Test de primalité (`GET /est_premier/{n}`) :**
  ```bash
  curl http://localhost:8000/est_premier/17
  # Réponse 200: {"resultat": {"n": 17, "est_premier": true}, "erreur": null, "version": "1.1.0"}
  ```
- **PPCM (`GET /ppcm/{a}/{b}`) :**
  ```bash
  curl http://localhost:8000/ppcm/12/18
  # Réponse 200: {"resultat": {"a": 12, "b": 18, "ppcm": 36}, "erreur": null, "version": "1.1.0"}
  ```

### Module Conversion
- **Celsius vers Fahrenheit (`GET /celsius_fahrenheit/{celsius}`) :**
  ```bash
  curl http://localhost:8000/celsius_fahrenheit/0
  # Réponse 200: {"resultat": {"celsius": 0.0, "fahrenheit": 32.0}, "erreur": null, "version": "1.1.0"}
  ```
- **Kilomètres vers Miles (`GET /km_miles/{km}`) :**
  ```bash
  curl http://localhost:8000/km_miles/10
  # Réponse 200: {"resultat": {"km": 10.0, "miles": 6.21371}, "erreur": null, "version": "1.1.0"}
  ```
- **Euros vers devise (`GET /euros_devise/{euros}`) :**
  ```bash
  curl http://localhost:8000/euros_devise/10
  # Réponse 200: {"resultat": {"euros": 10.0, "devise": 10.5}, "erreur": null, "version": "1.1.0"}
  ```
- **Kilogrammes vers Livres (`GET /kg_livres/{kg}`) :**
  ```bash
  curl http://localhost:8000/kg_livres/10
  # Réponse 200: {"resultat": {"kg": 10.0, "livres": 22.0462}, "erreur": null, "version": "1.1.0"}
  ```

### Module Texte
- **Vérification de palindrome (`GET /palindrome/{mot}`) :**
  ```bash
  curl http://localhost:8000/palindrome/radar
  # Réponse 200: {"resultat": {"mot": "radar", "resultat": true}, "erreur": null, "version": "1.1.0"}
  ```
- **Comptage des voyelles (`GET /voyelles?texte=...`) :**
  ```bash
  curl "http://localhost:8000/voyelles?texte=python"
  # Réponse 200: {"resultat": {"texte": "python", "nombre_voyelles": 2}, "erreur": null, "version": "1.1.0"}
  ```
- **Inversion de texte (`GET /inverser?texte=...`) :**
  ```bash
  curl "http://localhost:8000/inverser?texte=python"
  # Réponse 200: {"resultat": {"texte_original": "python", "texte_inverse": "nohtyp"}, "erreur": null, "version": "1.1.0"}
  ```
- **Comptage des mots (`GET /compter_mots?texte=...`) :**
  ```bash
  curl "http://localhost:8000/compter_mots?texte=bonjour%20le%20monde"
  # Réponse 200: {"resultat": {"texte": "bonjour le monde", "nombre_mots": 3}, "erreur": null, "version": "1.1.0"}
  ```

---

## 4. Tests et Qualité

### Lancer les tests unitaires et d'intégration
```bash
pytest -v
```

### Vérifier la couverture de code (seuil minimal 80 %)
```bash
pytest -v --cov=app --cov-fail-under=80
```

### Linter et formateur avec Ruff
```bash
ruff check .
```

---

## 5. Contribuer

Le projet applique la stratégie **GitHub Flow** :
1. Partir d'une branche `main` à jour :
   ```bash
   git switch main
   git pull origin main
   ```
2. Créer une branche dédiée nommée selon la convention `type/numéro-description` :
   ```bash
   git switch -c feat/12-ma-fonctionnalite
   ```
3. Effectuer des **commits atomiques** au format [Conventional Commits](https://www.conventionalcommits.org/) :
   - `feat:` nouvelle fonctionnalité
   - `fix:` correction de bug
   - `test:` ajout ou modification de tests
   - `docs:` documentation
   - `chore:` maintenance et outillage
4. Pousser la branche et ouvrir une **Pull Request** vers `main`.
5. Obtenir au moins une relecture argumentée et l'approbation d'un pair avec des tests CI validés avant fusion.

---

## 6. Équipe

| Membre | Rôle & Modules pris en charge |
| :--- | :--- |
| **Justinbdna** | Module `validation` (`email_valide`, `mdp_robuste`, `code_postal`, `telephone_valide`), route `POST /lot`, format commun `app/reponse.py`, tests d'API et documentation |
| **DaupinDavid** | Module `math` (`factorielle`, `est_premier`, `pgcd`, `ppcm`), gestion des erreurs partagée `app/erreurs.py` |
| **Thikana17** | Module `conversion` (`celsius_fahrenheit`, `km_miles`, `euros_devise`, `kg_livres`) |
| **aboulfaidhafsa** | Module `texte` (`est_palindrome`, `compter_voyelles`, `inverser`, `compter_mots`) |

---

## Licence
Ce projet est distribué sous licence MIT. Consultez le fichier [LICENSE](LICENSE) pour plus de détails.
