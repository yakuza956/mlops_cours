# Fiche TP3 - Modele de boosting

## Contexte
Le TP3 introduit la premiere vraie phase de modelisation: transformer les evenements e-commerce en base d'apprentissage, puis entrainer un modele de classification binaire avec LightGBM.

## Objectif du TP
- Construire un dataset au niveau session-produit.
- Creer la cible `purchased` (achat = 1, sinon 0).
- Realiser le feature engineering pour entrainer un modele.
- Evaluer les performances avec des metriques adaptees au besoin marketing.

## Donnees utilisees
- Fichier d'entree: `data/sample.csv`
- Notebook: `notebooks/3. Modele de boosting.py`

## Etapes realisees
1. Chargement des evenements et nettoyage des sessions nulles.
2. Creation de la cible `purchased` via `event_type == "purchase"` puis agregation par `user_session` et `product_id`.
3. Construction de variables comportementales:
   - `num_views_session`
   - `num_views_product`
   - `duration` de session
   - variables temporelles (`hour`, `minute`, `weekday`)
4. Enrichissement des categories:
   - extraction `category` et `sub_category` a partir de `category_code`.
5. Preparation des features:
   - encodage des variables categorielles (`brand`, `category`, `sub_category`)
   - separation `X` / `y`
   - split train/test.
6. Entrainement d'un `LGBMClassifier`.
7. Evaluation via F1 et validation croisee repetee pour verifier la stabilite des scores.

## Resultats a retenir
- Le modele est performant avec un bon compromis precision/rappel via le F1-score.
- Les ecarts train/test restent limites, ce qui indique un sur-apprentissage non dominant.
- Le cadre business impose de surveiller surtout les faux negatifs (clients potentiellement acheteurs non detectes).

## Interpretation business
Le but n'est pas juste de predire correctement, mais d'aider le marketing a pousser une offre au bon moment pendant la session utilisateur. Rater un acheteur potentiel (faux negatif) coute plus cher metierement qu'un faux positif.

## Erreurs frequentes et solutions
- **Chemin de donnees incorrect**
  - Verifier `H:\MLOPS\mlops_cours\data\sample.csv`.
- **Problemes d'environnement**
  - Lancer depuis la racine projet avec `uv run marimo edit "notebooks/3. Modèle de boosting.py"`.
- **Incoherences de types**
  - Forcer les types de colonnes avant entrainement si necessaire.
- **Fuite de donnees**
  - Garder une logique claire: creation des features puis split train/test.

## Lien avec la suite du cours
Ce TP pose la base des prochains sujets:
- optimisation d'hyper-parametres (TP4),
- validation et interpretabilite (TP5),
- puis industrialisation MLOps (pipelines, tests, tracking, API).

## Pitch oral (1 minute)
"Dans le TP3, j'ai transforme des evenements e-commerce en un dataset session-produit avec une cible binaire `purchased`. J'ai construit des variables de comportement utilisateur, temporelles et produit, puis entraine un LightGBM pour predire l'achat en session. J'ai evalue le modele avec le F1-score et une validation croisee repetee pour verifier la robustesse. Cote metier, j'ai insiste sur la reduction des faux negatifs, car ne pas detecter un client qui allait acheter impacte directement l'efficacite des actions marketing."
