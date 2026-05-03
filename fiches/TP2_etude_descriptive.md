# Fiche TP2 - Etude descriptive

## Contexte
Le TP2 consiste a analyser un echantillon de donnees e-commerce pour comprendre les variables disponibles avant la phase de modelisation.

## Objectif du TP
- Charger et explorer le fichier `data/sample.csv`.
- Comprendre la signification des colonnes (temps, evenement, produit, utilisateur).
- Identifier les variables utiles pour predire si un utilisateur achetera pendant sa session.

## Donnees utilisees
- Fichier attendu: `data/sample.csv`
- Chemin projet: `H:\MLOPS\mlops_cours\data\sample.csv`
- Type: evenements utilisateurs (visite, panier, achat, etc.)

## Etapes realisees
1. Lancement du notebook Marimo `notebooks/2. Etude descriptive.py`.
2. Chargement des donnees avec `pandas`.
3. Verification de la taille de l'echantillon et de l'utilisation memoire.
4. Analyse univariee des principales variables.
5. Observation des tendances utiles pour la suite du pipeline ML.

## Variables cles a retenir
- `event_time`: horodatage UTC de l'evenement.
- `event_type`: type d'action utilisateur.
- `product_id`, `category_id`, `category_code`, `brand`, `price`: informations produit.
- `user_id`, `user_session`: informations utilisateur/session.

## Ce que j'ai appris
- Une bonne comprehension des donnees est indispensable avant l'entrainement.
- La qualite des features futures depend directement de cette phase.
- Le placement du dataset et l'environnement Python sont critiques pour executer les TP sans blocage.

## Erreurs rencontrees et solutions
- `ModuleNotFoundError: marimo`
  - Solution: installer les dependances du projet (`uv sync`) depuis la racine `mlops_cours`.
- `No pyproject.toml found`
  - Solution: executer les commandes depuis `H:\MLOPS\mlops_cours` (et non `H:\MLOPS`).
- Dataset introuvable
  - Solution: placer `sample.csv` dans `data/` a la racine du projet.

## Lien avec la suite du cours
Ce TP alimente directement les prochains TP de modelisation, validation et MLOps (pipeline, tests, tracking MLflow, API).

## Pitch oral (1 minute)
"Dans le TP2, j'ai effectue une etude descriptive du jeu de donnees e-commerce pour preparer la modelisation. J'ai charge un echantillon, analyse les variables temporelles, utilisateur et produit, puis identifie les informations utiles pour predire un achat en session. J'ai aussi resolu les problemes d'environnement et de chemin de donnees. Cette etape est fondamentale car elle conditionne la qualite des features et donc les performances du modele dans la suite du pipeline MLOps."
