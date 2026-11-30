---
layout: post
title: "IA et statistique officielle : valider les cartes de cultures et les imputations"
date: 2026-11-30
author: Dramane Bako
description: "Cinq évolutions sur l’intégration de l’observation de la Terre, l’incertitude liée à l’imputation, la traçabilité des révisions, le masquage des textes libres et la culture statistique."
lang: fr
translation_key: weekly-ai-update-2026-11-30
permalink: /fr/2026/11/30/ia-statistique-cartes-cultures-imputation/
categories: [IA, Recherche par sondage, Veille]
tags: [IA, enquetes, statistiques-officielles, donnees-administratives]
coverage_period: "Du 23 au 30 novembre 2026"
source_count: "7 liens vers les sources"
why_it_matters: "La précision d’une carte ou d’une imputation ne suffit pas à établir la qualité de l’estimation publiée."
practical_action: "Comparer une estimation de superficie cultivée à des observations de terrain indépendantes et chiffrer l’incertitude associée à l’écart."
last_updated: 2026-11-30
---

## Synthèse

Pour les équipes chargées des enquêtes et des recensements, les travaux de cette semaine invitent à évaluer l’IA à l’échelle de la statistique publiée. Dans un rapport présenté lors d’un webinaire le 26 novembre, la Banque asiatique de développement (BAsD) a rappelé l’importance des enquêtes de terrain et des données administratives pour intégrer l’observation de la Terre à la production régulière de statistiques agricoles. Une revue scientifique publiée le 24 novembre explique comment une bonne prédiction des valeurs manquantes peut malgré tout fausser l’inférence. Deux fonctionnalités bêta de Databricks servent à repérer les effets d’une révision et les informations sensibles dans les textes libres. Le modèle de maturité de la CEE-ONU sur la culture statistique permet d’examiner la capacité des usagers à interpréter et à vérifier les chiffres obtenus par l’intermédiaire d’outils numériques. [1–5]

## Vue d’ensemble

| Évolution | Étape du cycle statistique | Maturité | Usage pratique |
|---|---|---|---|
| Rapport de la BAsD et webinaire du 26 novembre sur l’observation de la Terre | Conception, collecte, intégration | Rapport publié, avec des cas d’utilisation régulière en production | Valider les cartes de cultures sur un échantillon de terrain indépendant [1, 2] |
| Revue des méthodes d’imputation, 24 novembre | Traitement, analyse | Méthodes d’IA émergentes décrites dans une revue scientifique publiée | Comparer les estimations pondérées et leur incertitude [3] |
| Analyse d’impact dans Unity Catalog, 23 novembre | Intégration, validation, production de rapports | Préversion bêta de l’éditeur | Repérer les produits touchés par la révision d’une source [4] |
| Signature 2.0 de `ai_mask` dans Databricks, 23 novembre | Nettoyage, codification, confidentialité | Préversion bêta de l’éditeur. La version 1.0 reste celle par défaut | Détecter les informations sensibles avant la codification [4] |
| Modèle de maturité de la CEE-ONU sur la culture statistique, présenté dans la semaine | Diffusion, évaluation | Cadre d’autoévaluation publié et stable | Vérifier que les usagers savent retrouver un chiffre et en comprendre les limites [5] |

## Conception, collecte et intégration

**1. Croiser l’observation de la Terre avec les données de terrain et les sources administratives.** Le supplément de la BAsD paru en novembre et le webinaire du 26 novembre examinent comment combiner les images satellitaires, les drones et l’apprentissage automatique avec les enquêtes de terrain et les données administratives. Le supplément décrit le dispositif indonésien de suivi des superficies rizicoles, qui combine une base de sondage aréolaire, des observations régulières de terrain et des images satellitaires. Une étude de cas antérieure de la BAsD, dans la province d’An Giang au Viet Nam, a utilisé des images satellitaires et des observations de terrain pour cartographier les rizières. La comparaison avec les totaux administratifs a fait ressortir des écarts à examiner. Pour une enquête agricole, réserver un échantillon probabiliste indépendant à la validation de la carte. Harmoniser entre les sources la définition de la culture, la campagne de référence et la mesure de la superficie. Évaluer ensuite les erreurs de couverture et de classification par zone agroécologique et taille de parcelle. Comparer les estimations de superficie fondées sur le seul plan de sondage à celles qui utilisent la carte comme information auxiliaire, et chiffrer l’incertitude dans les deux cas. [1, 2]

## Traitement, codification et analyse

**2. Mesurer l’effet de l’imputation sur les estimations.** Kassanis et Panagiotakos passent en revue les méthodes statistiques et les méthodes d’IA appliquées aux données manquantes. Ils soulignent que l’imputation simple peut sous-estimer l’incertitude et qu’une bonne précision prédictive renseigne peu sur la préservation de la variabilité et des relations entre variables. Les auteurs estiment que les méthodes d’imputation fondées sur les modèles de diffusion restent insuffisamment validées. Pour traiter les effectifs de cheptel manquants, comparer une imputation par donneur à une imputation multiple faisant appel à l’apprentissage automatique. Tenir compte du plan de sondage lorsque c’est pertinent, simuler des mécanismes plausibles de données manquantes, puis comparer les totaux pondérés, les estimations par domaine et la couverture des intervalles au fil des simulations. Conserver un indicateur distinguant les valeurs observées des valeurs imputées. [3]

**3. Vérifier les répercussions des révisions en aval.** Selon Databricks, la fonctionnalité bêta d’Unity Catalog recense les éléments qui dépendent d’une table ou d’une colonne source, avec leurs responsables et leur niveau d’impact. Genie Code peut résumer l’impact et exporter la liste des responsables. Un institut de statistique pourrait s’appuyer sur une révision de la nomenclature d’un registre d’exploitations pour vérifier si le catalogue repère les règles de contrôle, les tableaux d’estimation et les produits de diffusion concernés. Confronter les résultats à un inventaire indépendant qui couvre aussi les traitements sous R ou Stata et les tableaux de bord hébergés ailleurs. Consigner et valider les suites données pour chaque produit touché. [4]

**4. Évaluer le masquage automatique avant de transmettre les textes aux équipes de codification.** Databricks a introduit en bêta une signature de la fonction `ai_mask` qui accepte une liste de classificateurs prédéfinis et utilise un modèle de détection de l’éditeur pour masquer les informations sensibles. Un essai sur des commentaires synthétiques et des exemples approuvés peut mesurer les identifiants résiduels et la part de texte masquée à tort, en incluant des noms locaux, des variantes orthographiques et des réponses mêlant plusieurs langues. Vérifier que le texte restant permet toujours de codifier correctement la profession ou l’activité. Tout extrait destiné à sortir de l’environnement sécurisé doit faire l’objet de son propre contrôle du risque de divulgation. [4]

## Diffusion et évaluation

**5. Vérifier que les usagers comprennent les statistiques obtenues par l’intermédiaire de l’IA.** Le modèle de culture statistique de la CEE-ONU propose aux instituts nationaux de statistique une autoévaluation structurée autour de six thèmes, dont la désinformation, les outils numériques et l’évaluation. Les supports du webinaire de novembre présentent le modèle comme un outil d’amélioration interne. Pour évaluer un assistant bilingue d’accès aux données, demander aux usagers de remonter d’une réponse au tableau officiel, d’identifier la série et la période de référence, puis d’expliquer une révision ou un indicateur d’incertitude. Comparer les résultats par langue et groupe d’usagers, et donner accès au tableau officiel et à ses métadonnées depuis chaque réponse. [5]

## Précautions de mise en œuvre et de gouvernance

- Figer la version des données, des nomenclatures et du modèle, ainsi que l’échantillon de validation, pour chaque essai. Désigner la personne responsable de la validation statistique et conserver la trace des corrections manuelles et des révisions.
- Examiner l’accès aux coordonnées, leur durée de conservation et les risques de divulgation avant tout appariement avec un registre. Conserver les données identifiantes dans l’environnement autorisé.
- Fixer les seuils d’acceptation avant le pilote. Selon le cas, retenir les erreurs d’estimation par domaine, la couverture des intervalles, les identifiants résiduels et la charge de révision. Prévoir une procédure de repli si les seuils ne sont pas atteints ou si l’éditeur modifie la fonctionnalité.

## Conséquences pour les instituts de statistique

Le plan de sondage et les paramètres à estimer déterminent les vérifications à effectuer. Pour les superficies cultivées et les valeurs manquantes, les méthodologues peuvent comparer les estimations pondérées et leur incertitude. Pour le masquage et la traçabilité des dépendances, les équipes peuvent rechercher les omissions dans leur propre environnement de traitement. Les services de diffusion peuvent mesurer la capacité des usagers à vérifier les sources et à interpréter les réserves méthodologiques, en complément d’indicateurs opérationnels comme le temps de réponse.

## Prochaines actions

1. Choisir une culture et une campagne de référence, puis réserver un échantillon probabiliste d’observations de terrain à la validation indépendante.
2. Rejouer un cycle d’enquête en simulant la non-réponse partielle, puis comparer les méthodes d’imputation sur les estimations pondérées et la couverture des intervalles.
3. Simuler la révision d’un registre et comparer les effets repérés par le catalogue à un inventaire indépendant des répercussions attendues.
4. Tester ensemble le masquage et la codification sur des exemples multilingues approuvés, en relevant les identifiants résiduels et les informations utiles à la codification qui ont été perdues.
5. Soumettre les mêmes tâches de vérification des sources et d’interprétation en français et en anglais aux utilisateurs d’un assistant d’accès aux données publiques.

## Sources

1. Banque asiatique de développement (novembre 2026), [*Scaling Earth Observation for Agricultural Statistics*](https://www.adb.org/publications/key-indicators-2026-special-supplement), supplément spécial des *Key Indicators for Asia and the Pacific 2026* et [webinaire du 26 novembre](https://www.adb.org/news/events/scaling-earth-observation-agricultural-statistics-live-webinar).
2. Banque asiatique de développement, Southeast Asia Development Solutions (9 avril 2026), [*Deploying Remote Sensing to Improve Rice Area Monitoring in Viet Nam*](https://seads.adb.org/articles/deploying-remote-sensing-improve-rice-area-monitoring-viet-nam), étude de cas citée à titre de contexte.
3. Kassanis, K. et Panagiotakos, D. (24 novembre 2026), [*Statistical and Artificial Intelligence Methodologies for Data Imputation: A Review*](https://jds-online.org/journal/JDS/article/1507/info), *Journal of Data Science*, DOI 10.6339/26-JDS1253.
4. Databricks (23 novembre 2026), [notes de version de novembre 2026 pour AWS](https://docs.databricks.com/aws/en/release-notes/product/2026/november), rubriques sur l’analyse d’impact dans Unity Catalog et la signature 2.0 de `ai_mask`.
5. CEE-ONU (novembre 2026), [*Maturity Model for Statistical Literacy Capability of National Statistical Offices*](https://unece.org/statistics/documents/2026/10/reports/maturity-model-statistical-literacy-capability), page de présentation et [support du webinaire de l’ONS](https://unece.org/sites/default/files/2026-11/StatLiteracy2026_webinar_UK.pdf).
