---
layout: post
title: "L’IA au service de la statistique officielle : de la codification à la recherche de données"
date: 2026-12-21
author: Dramane Bako
description: "Cinq nouveautés sur la mesure des usages de l’IA, le contrôle des traitements et l’accès aux tableaux officiels, ainsi que sept usages ajoutés au répertoire."
lang: fr
translation_key: weekly-ai-update-2026-12-21
permalink: /fr/2026/12/21/ia-statistique-de-la-codification-a-la-recherche/
categories: [IA, Recherche par sondage, Veille]
tags: [IA, enquetes, statistiques-officielles, donnees-administratives]
coverage_period: "14–20 décembre 2026"
source_count: "16 sources"
last_updated: 2026-12-21
toc: true
---

## Résumé exécutif

Idescat propose désormais aux assistants d’IA un accès public aux statistiques officielles de la Catalogne. Les publications d’Eurostat sur les TIC dans les entreprises et les ménages rappellent que des indicateurs apparemment proches peuvent avoir des définitions et des dénominateurs différents. Deux nouveautés commerciales offrent des pistes pour tester l’aide à la codification et au contrôle des données. La série mensuelle d’Anthropic montre, quant à elle, pourquoi un changement de méthode de classification peut nécessiter un retraitement des séries historiques. Pour les instituts de statistique, les priorités immédiates sont de conserver l’identifiant du tableau avec chaque chiffre diffusé et de vérifier les erreurs susceptibles de modifier les estimations pondérées.

## En bref

| Nouveauté | Étape du processus statistique | Maturité | Essai pratique |
|---|---|---|---|
| Publications d’Eurostat sur l’usage de l’IA en 2026, 15 et 17 décembre [1] | Conception, collecte, analyse | Statistiques officielles publiées | Vérifier que les répondants distinguent usage, fréquence et finalité |
| Gemini Decision 2, 15 décembre [2] | Traitement, codification, validation | API accessible dans Google AI Studio. Préversion publique dans Gemini for business | Mesurer le rappel des codes rares et étalonner les seuils de renvoi |
| Mistral Workflows, 17 décembre [3] | Intégration, contrôle et correction | Outil d’orchestration en disponibilité générale | Reprendre un traitement interrompu et vérifier qu’une correction n’est appliquée qu’une fois |
| Mise à jour de l’Economic Index d’Anthropic, 15 décembre [4] | Analyse, publication | Série expérimentale publiée à partir de données du fournisseur | Recoder une période commune et quantifier la rupture |
| Rubrique des outils d’IA d’Idescat, 18 décembre [5] | Diffusion | Serveur et extension publics. WebMCP expérimental | Vérifier le tableau, la période, l’unité et la zone géographique |

## Conception et collecte

**1. Préciser le champ et le dénominateur de chaque indicateur.** Selon Eurostat, dans les secteurs couverts, 32,5 % des entreprises de l’UE comptant au moins 10 personnes occupées, y compris les travailleurs indépendants, utilisaient des technologies d’IA en 2026. Une publication distincte, issue de l’enquête sur les TIC auprès des ménages, indique que 47,9 % des personnes âgées de 16 à 74 ans avaient utilisé un outil d’IA générative au cours des trois mois précédents. Les deux résultats portent sur des populations et des technologies différentes. Avant d’ajouter des questions à une enquête auprès des entreprises ou des ménages, tester si les répondants interprètent de la même façon les fonctionnalités d’IA intégrées, les usages professionnels ou personnels et les essais ponctuels. Publier le libellé exact de la question, la population couverte et la période de référence avec chaque estimation. [1]

## Traitement, intégration et validation

**2. Orienter les cas de codification incertains vers une vérification manuelle.** Gemini Decision 2 attribue un score à des options prédéfinies à partir de différents supports, dont le texte et les PDF. Sur un corpus autorisé, lui faire évaluer une liste restreinte de codes d’activité à partir de descriptions libres d’établissements. Comparer les résultats à la procédure en vigueur, sur un échantillon annoté comprenant des activités rares, des termes régionaux et des descriptions ambiguës. Étalonner les scores sur un jeu de données réservé à la validation avant de fixer un seuil de renvoi. Mesurer l’effet des erreurs de codification sur les totaux publiés par branche. [2]

**3. Assurer la traçabilité des corrections, y compris après une reprise.** Mistral a annoncé la disponibilité générale de Workflows. La documentation décrit la mise en attente pour validation humaine, la reprise après l’échec d’une étape et la journalisation. Lors d’un essai sur un extrait administratif synthétique, appliquer d’abord les règles de contrôle déterministes et soumettre les dossiers ambigus à un agent. Conserver les corrections proposées à part et donner un identifiant stable à chaque modification validée pour éviter qu’une relance la réapplique. Traiter la non-réponse partielle selon la procédure d’imputation approuvée. Consigner la valeur initiale ou son absence, la valeur révisée et le motif. Une étude exploratoire antérieure sur les réponses d’enquête générées par des modèles de langage souligne l’intérêt de vérifier les relations entre variables dans les sous-groupes, les comportements de réponse et les résultats des méthodes d’imputation de référence avant de tirer des inférences. [3, 6]

## Analyse, publication et diffusion

**4. Retraiter une période commune lors d’un changement de classification.** Avec sa publication de décembre, Anthropic passe à une diffusion mensuelle d’indicateurs tirés de l’activité sur Claude. Le producteur harmonise la classification entre les mois et révise l’échantillonnage, le filtrage et l’attribution géographique. Il présente cette série comme un nouveau point de départ. Un institut qui exploite des données de plateforme ou des textes administratifs peut appliquer l’ancien et le nouveau traitement sur une même période, comparer les parts par catégorie et publier une note de rupture. Les parts de conversations renseignent sur l’activité de la plateforme. Préciser quels utilisateurs et quelles activités sont couverts. [4]

**5. Faciliter la consultation et la citation du tableau officiel.** Le 18 décembre, Idescat a lancé une rubrique qui rassemble un serveur Model Context Protocol (MCP) ouvert en juillet, un accès WebMCP expérimental introduit en novembre et une extension publiée en décembre. Cette extension installe à la fois la connexion au serveur et des instructions pour les assistants d’IA. Un institut peut commencer par un seul tableau public et varier, dans ses requêtes de test, la période de référence, le découpage géographique, l’unité et la langue. Demander à l’assistant de fournir l’identifiant et le lien du tableau, puis vérifier leur concordance avec les cellules renvoyées. Inclure des éditions périmées, des révisions et des ventilations indisponibles. [5]

## Nouveaux usages dans le suivi des outils d’IA

Ces sept usages viennent d’être vérifiés pour le répertoire. Ils correspondent à des déploiements antérieurs ou à des services publics déjà documentés, distincts des cinq nouveautés de la semaine.

- **Chili.** L’[outil de codification du recensement de 2024]({{ '/fr/suivi-outils-ia/' | relative_url }}#ine-chile-census-2024-coding) a utilisé des réseaux de neurones adaptés à l’espagnol pour coder la profession et la branche d’activité. [11]
- **Indonésie.** [AIDA dans Halo PST]({{ '/fr/suivi-outils-ia/' | relative_url }}#bps-jatim-aida) et [LATIFA]({{ '/fr/suivi-outils-ia/' | relative_url }}#bps-jateng-latifa) facilitent la recherche d’informations statistiques. Le bureau de Sanggau a documenté en 2024 le déploiement de [KAWAN]({{ '/fr/suivi-outils-ia/' | relative_url }}#bps-sanggau-kawan) sur WhatsApp. [8–10]
- **Italie.** L’[agent conversationnel d’Istat.it]({{ '/fr/suivi-outils-ia/' | relative_url }}#istat-website-chatbot) facilite la recherche sur le site institutionnel. L’[assistant du centre de contact]({{ '/fr/suivi-outils-ia/' | relative_url }}#istat-contact-centre-assistant) oriente les utilisateurs et les répondants aux enquêtes. L’[assistant d’IstatData]({{ '/fr/suivi-outils-ia/' | relative_url }}#istatdata-ai-assistant) facilite l’exploration des tableaux officiels. [12–13]

## Précautions de mise en œuvre et de gouvernance

- Commencer avec des données synthétiques ou publiques. Avant de traiter des données identifiantes, valider la finalité, les accès, le lieu de traitement et les modalités de conservation et de suppression des requêtes, des documents et des journaux. Examiner les risques pour la vie privée à chaque étape et limiter la journalisation aux besoins d’audit. [7]
- Désigner à l’avance les responsables habilités à valider une correction ou une diffusion. Consigner les versions du modèle, des instructions, des sources et des nomenclatures. Prévoir de pouvoir reproduire ou annuler un lot de corrections.
- Évaluer les résultats par langue, domaine de publication et fréquence des codes. Examiner les effets sur les totaux pondérés et sur l’incertitude, ainsi que les gains de temps. Garder la procédure en vigueur disponible si les seuils de qualité fixés ne sont pas atteints.

## Implications pour les instituts de statistique

Associer un indicateur de qualité à chaque mesure de productivité. Pour la codification, suivre le temps de vérification et les variations des totaux pondérés par branche. Pour la diffusion, suivre le délai de réponse et la part des réponses qui reproduisent la valeur officielle et citent le bon tableau. Confier au responsable du produit statistique la décision de mise en service au vu de ces résultats.

## Prochaines actions

1. Revoir le libellé, le champ et la période de référence d’une question sur l’usage de l’IA avant la prochaine collecte.
2. Constituer un échantillon de codification annoté qui inclut des activités rares et fixer un seuil de renvoi par comparaison avec la procédure actuelle.
3. Tester sur des données synthétiques une correction acceptée, une correction rejetée et la relance d’un lot.
4. Mesurer l’effet d’un changement de classification sur une série historique en retraitant une période commune.
5. Tester des requêtes dans les deux langues sur un tableau public, y compris pour une édition périmée et une ventilation indisponible.

## Sources

1. Eurostat (15 et 17 décembre 2026), [usage de l’IA dans les entreprises de l’UE](https://ec.europa.eu/eurostat/en/web/products-eurostat-news/w/ddn-20261215-2) et [usage de l’IA générative par les particuliers](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261217-3).
2. Google DeepMind (15 décembre 2026), [présentation de Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/).
3. Mistral AI (17 décembre 2026), [disponibilité générale de Workflows](https://docs.mistral.ai/resources/release-notes/workflows-ga).
4. Anthropic (15 décembre 2026), [données et méthodologie de l’Economic Index](https://www.anthropic.com/research/economic-index-data-release-december-2026).
5. Idescat (18 décembre 2026), [nouvelle rubrique consacrée aux outils d’IA](https://www.idescat.cat/novetats/?id=5802&lang=en).
6. Leger et al. (6 décembre 2026), [audit des réponses d’enquête générées par des modèles de langage](https://arxiv.org/abs/2612.09959), prépublication exploratoire.
7. NIST (8 décembre 2026), [cadre de protection de la vie privée, version 1.1](https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final), document de référence.
8. Bureau central de statistique d’Indonésie, [AIDA dans Halo PST](https://blitarkab.bps.go.id/id/news/2026/06/24/1398/halo-pst-edisi-24-juni-2026.html) (24 juin 2026) et [usage de l’IA générative dans Halo PST et LATIFA](https://www.bps.go.id/id/news/2026/06/30/917/inovasi-ai-bps-raih-pengakuan-nasional-di-digital-innovation-awards-2026.html) (30 juin 2026).
9. Bureau central de statistique d’Indonésie, Sanggau (23 juillet 2024), [lancement de KAWAN et fonctions de traitement du langage](https://sanggaukab.bps.go.id/id/news/2024/07/23/29/peresmian-chatbot-kawan-bps-sanggau--inovasi-digital-dalam-pelayanan-statistik.html).
10. Bureau central de statistique d’Indonésie, Java central, [service public LATIFA](https://latifa.jateng.pro/).
11. INE du Chili, [rapport d’exécution du recensement de 2024, traitement postcensitaire](https://censo2024.ine.gob.cl/wp-content/uploads/2025/05/MEMORIA-CENSO-2024.pdf#page=101).
12. Istat, [lancement de l’agent conversationnel d’Istat.it](https://www.istat.it/notizia/e-online-il-nuovo-chatbot-di-istat-it/) (25 juillet 2025) et [présentation des projets d’IA](https://www.istat.it/listituto/attivita/lintelligenza-artificiale-e-listat/progetti-realizzati-ai/).
13. Istat (décembre 2026), [utilisation du centre de contact et analyse des échanges](https://www.istat.it/storage/16-CNS/Poster-Area_5/14_5-roberta-roncati.pdf).
