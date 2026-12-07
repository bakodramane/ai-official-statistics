---
layout: post
title: "IA et statistique officielle : remonter des résultats à leurs sources"
date: 2026-12-07
author: Dramane Bako
description: "Cinq nouveautés sur la géographie des recensements, l’extraction documentaire, le codage et l’accès aux tableaux et métadonnées statistiques."
lang: fr
translation_key: weekly-ai-update-2026-12-07
permalink: /fr/2026/12/07/ia-statistique-tracabilite-sources/
categories: [IA, Recherche par sondage, Veille]
tags: [IA, enquetes, statistiques-officielles, donnees-administratives]
coverage_period: "30 novembre–7 décembre 2026, avec une nouveauté du 26 novembre"
source_count: "8 liens vers les sources"
why_it_matters: "Un code géographique erroné, une unité mal lue ou une note de révision obsolète peuvent modifier une statistique ou son interprétation."
practical_action: "Choisir un résultat statistique et retrouver le document source, les règles de traitement et la version du tableau publié."
last_updated: 2026-12-07
---

## En bref

Cinq nouveautés donnent aux instituts nationaux de statistique (INS) des moyens de vérifier la traçabilité des résultats produits avec l’IA. Un atelier des Nations Unies sur les recensements a inscrit à son programme la préparation des données géospatiales et les métadonnées lisibles par machine. Google propose en préversion deux modes de contrôle des champs extraits par rapport au texte reconnu, et BharatGen a publié un modèle qui extrait directement des valeurs de documents numérisés. Une formation régionale aborde la comparaison de méthodes de classification. Enfin, Azure Databricks a généralisé l’interrogation conjointe de fichiers catalogués et de données structurées, ce qui permet aux équipes de diffusion de vérifier si les réponses renvoient au bon tableau et à la bonne version. [1–5]

## Tableau de synthèse

| Nouveauté | Étape du processus statistique | Maturité | Cas d’usage |
|---|---|---|---|
| Séance des Nations Unies sur l’IA appliquée au recensement, 4 décembre | Conception, collecte, intégration | Pratique émergente, programme publié | Repérer les rattachements douteux aux zones de dénombrement [1] |
| Contrôle paramétrable des extractions dans Google Document AI, 30 novembre | Saisie, contrôle, validation | Préversion privée, sur autorisation | Comparer les contrôles strict et assoupli sur des registres numérisés [2] |
| Patram 1.5 de BharatGen, 26 novembre | Saisie, nettoyage, codage | Modèle émergent à poids téléchargeables | Soumettre à un contrôle manuel les champs ambigus de formulaires multilingues [3] |
| Formation ISAP–BAsD, prévue à partir du 7 décembre | Codage, traitement, évaluation | Programme de formation publié | Comparer des méthodes de codage des professions ou des activités [4] |
| Analyse de fichiers avec les agents Genie d’Azure Databricks, 4 décembre | Analyse, préparation des publications, diffusion | Fonctionnalité stable, disponibilité générale | Interroger conjointement les tableaux publiés et leurs notes de révision [5] |

## Conception, collecte et intégration

**1. Vérifier les rattachements géographiques du recensement sur un échantillon indépendant.** À Bangkok, la Division de statistique des Nations Unies et la Commission économique et sociale pour l’Asie et le Pacifique (CESAP) ont inscrit à leur atelier une séance sur l’IA géospatiale appliquée aux recensements de la population et de l’habitat. Le programme traite aussi de l’usage responsable de l’IA et de la facilité avec laquelle les outils automatisés peuvent retrouver les données officielles et leurs métadonnées. Avant la collecte, un INS pourrait signaler les rattachements incertains entre une adresse et sa zone de dénombrement. Une équipe de cartographie ou de terrain vérifierait un échantillon de rattachements signalés et non signalés. L’INS pourrait alors mesurer les erreurs et les absences de rattachement par type d’habitat et en examiner les effets sur les dénombrements par zone et sur la couverture apparente. Le programme renseigne sur les thèmes de la séance. La mesure des gains en production nécessiterait des résultats par pays. [1]

## Saisie, contrôle et codage

**2. Comparer le contrôle strict et le contrôle assoupli sur des documents numérisés.** Dans ses notes de version du 30 novembre, Google Cloud décrit une nouvelle option de contrôle pour l’extracteur personnalisé de Document AI. Le guide de configuration précise qu’il s’agit d’une préversion privée. Le mode strict exige une correspondance exacte avec le texte issu de la reconnaissance optique de caractères (OCR). Le mode assoupli accepte de légers écarts. Sur des extraits de registres dont l’utilisation est autorisée, comparer les deux modes à une référence établie par double saisie. Mesurer séparément les erreurs acceptées et les renvois en contrôle manuel pour les identifiants, les dates et les montants. Une correspondance exacte peut reproduire une erreur de reconnaissance. Les écarts sensibles doivent être vérifiés sur l’image de la page. [2]

**3. Vérifier dans quels cas le modèle s’abstient.** BharatGen a publié Patram 1.5, un modèle de vision et de langage à sept milliards de paramètres dont les poids sont téléchargeables. Ses concepteurs décrivent l’extraction à partir d’images de documents et la capacité du modèle à s’abstenir lorsque le contenu est ambigu. Tester ce comportement sur des formulaires flous, des champs réellement vides et des systèmes d’écriture peu représentés. Dans une enquête agricole, une superficie de parcelle manquante doit suivre la procédure habituelle de vérification ou d’imputation, avec indication explicite de son statut. Une superficie mal lue peut paraître plausible. En mesurer l’effet sur les totaux pondérés, en plus de l’exactitude champ par champ. Les essais du concepteur servent de point de départ à une validation locale. [3]

**4. Utiliser le programme de formation pour comparer des méthodes de codage.** L’Institut de statistique pour l’Asie et le Pacifique (ISAP) et la Banque asiatique de développement (BAsD) ont prévu une formation en ligne du 7 décembre 2026 au 22 janvier 2027. La note de présentation aborde la classification et la comparaison avec les méthodes classiques, avec des exemples reproductibles en R et des ressources complémentaires en Python. Pour un exercice interne, comparer un modèle aux règles ou au dictionnaire en vigueur sur des réponses d’enquête dont le code de référence a été établi indépendamment. Mesurer les erreurs sur les codes d’activité rares, la part des cas renvoyés au codage manuel et l’effet des divergences sur les estimations pondérées. [4]

## Analyse, préparation des publications et diffusion

**5. Vérifier que les réponses renvoient au bon tableau et à la bonne version.** Le 4 décembre, Azure Databricks a annoncé la disponibilité générale de l’analyse des fichiers stockés dans des volumes Unity Catalog par les agents Genie. La fonctionnalité, déployée progressivement, permet d’interroger des documents indexés et des données structurées dans un même échange. Pour un essai, associer à un tableau publié des notes méthodologiques et des notes de révision publiques. Demander l’estimation actuelle et la précédente pour plusieurs zones et périodes de référence. Évaluer l’exactitude du chiffre, l’unité, la version du tableau et la pertinence du passage cité. Inclure des cellules protégées par le secret statistique et des questions pour lesquelles aucun chiffre n’a été publié. [5]

## Précautions de mise en œuvre et de gouvernance

- Commencer avec des fichiers synthétiques, publics ou dont l’usage a été autorisé. Avant tout traitement de données identifiantes, vérifier les usages permis, le lieu d’hébergement, la durée de conservation et les droits d’accès aux documents et aux journaux de traitement.
- Conserver la version du document ou du tableau source, de la nomenclature, des règles d’extraction et du modèle. Pour chaque correction, consigner sa justification, la personne qui l’a validée et le statut de la valeur, observée, corrigée ou imputée.
- Fixer avant l’essai les seuils d’acceptation et de renvoi en contrôle manuel. Examiner les résultats selon la langue, la zone géographique, la qualité du document et le domaine statistique. Prévoir une procédure de repli si la fonctionnalité change ou si les seuils ne sont pas atteints.

## Enjeux pour les instituts nationaux de statistique

Associer à chaque indicateur technique une mesure liée au résultat statistique. Pour un recensement, compléter le taux de rattachement correct par la répartition des adresses non rattachées entre les zones de dénombrement. Pour le traitement d’une enquête, mesurer à la fois l’exactitude des champs et l’effet des erreurs sur les totaux pondérés. À la diffusion, accompagner le chiffre du tableau source, de la période de référence, de l’unité et du statut de révision pour que l’utilisateur puisse vérifier ce qu’il représente.

## Prochaines actions

1. Contrôler un échantillon d’adresses signalées et non signalées, en couvrant les zones d’habitat informel et les zones rurales.
2. Constituer un jeu d’images de test dont l’usage est autorisé, établir les valeurs de référence par double saisie, puis comparer les deux approches d’extraction au traitement en vigueur.
3. Rejouer le codage d’un lot de réponses avec des codes de référence validés et mesurer les erreurs sur les codes rares ainsi que la charge de contrôle manuel.
4. Tester un assistant d’interrogation de tableaux et de métadonnées sur les révisions, les unités, les chiffres indisponibles et les cellules protégées avant tout élargissement du dispositif.

## Sources

1. CESAP (4 décembre 2026), [manifestation associée à la dixième session du Comité de statistique sur l’IA et la statistique officielle](https://www.unescap.org/events/2026/cst10-associated-event-ai-and-official-statistics). Division de statistique des Nations Unies et CESAP (30 novembre–4 décembre 2026), [programme de l’atelier géostatistique, dont la séance sur l’IA géospatiale appliquée au recensement](https://www.un.org/globalgeospatial/sites/default/files/2026-11/EGISGI_Agenda_Bangkok_Workshop%20%2826%20Nov%29_0.pdf#page=11).
2. Google Cloud (30 novembre 2026), [notes de version de Document AI](https://docs.cloud.google.com/document-ai/docs/release-notes) et [guide de configuration du contrôle des extractions](https://docs.cloud.google.com/document-ai/docs/ce-grounding).
3. BharatGen (26 novembre 2026), [annonce de Patram 1.5](https://bharatgen.com/blogs/introducing-patram-1-5/) et [fiche du modèle](https://huggingface.co/bharatgenai/Patram1.5-7B).
4. CESAP–ISAP et BAsD (7 décembre 2026–22 janvier 2027), [note de présentation de la formation sur l’apprentissage automatique pour la statistique officielle et les indicateurs des ODD](https://www.unsiap.or.jp/sites/default/files/doc/2026-11/ConceptNote-MLOS.pdf).
5. Microsoft Learn (4 décembre 2026), [notes de version d’Azure Databricks AI/BI et Genie One](https://learn.microsoft.com/en-us/azure/databricks/ai-bi/release-notes/2026).
