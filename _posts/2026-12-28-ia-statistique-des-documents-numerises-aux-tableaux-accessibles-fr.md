---
layout: post
title: "L’IA au service de la statistique officielle : des documents numérisés aux tableaux accessibles"
date: 2026-12-28
author: Dramane Bako
description: "Cinq nouveautés sur le traitement de documents multilingues, la validation par lots, les changements de modèle et l’accessibilité, ainsi que quinze usages documentés pour le répertoire."
lang: fr
translation_key: weekly-ai-update-2026-12-28
permalink: /fr/2026/12/28/ia-statistique-des-documents-numerises-aux-tableaux-accessibles/
categories: [IA, Recherche par sondage, Veille]
tags: [IA, enquetes, statistiques-officielles, donnees-administratives]
coverage_period: "21–27 décembre 2026"
source_count: "29 sources"
last_updated: 2026-12-28
toc: true
---

## Résumé exécutif

La publication de modèles multilingues et une nouvelle étude comparative sur l’accessibilité des PDF répondent à deux problèmes situés aux extrémités de la chaîne statistique : lire correctement les documents sources et rendre les tableaux publiés utilisables par tous. Databricks a généralisé l’accès à son API de traitement asynchrone par IA. Anthropic a documenté les changements susceptibles d’affecter le code existant lors d’une mise à niveau. Lyzr a enrichi les possibilités de répéter les évaluations des assistants. Pour un institut de statistique, un même critère s’applique à ces usages : pouvoir remonter d’un chiffre à sa source, vérifier le respect des règles et s’assurer que le public peut le lire correctement.

## En bref

| Évolution | Étape du processus statistique | Maturité | Vérification pratique |
|---|---|---|---|
| Rapport technique Villanova2, 21 décembre [1] | Collecte, intégration et traitement | Émergente. Modèles ouverts et évaluation par les auteurs | Vérifier l’extraction par langue, format de formulaire et champ |
| API asynchrone de Databricks, 22 décembre [2] | Traitement et validation | API généralement disponible. Tâches d’IA intégrées en version bêta | Rapprocher chaque résultat de la liste des enregistrements d’entrée |
| Modèles Claude 5.6 et mise à jour de l’API, 21–22 décembre [3] | Développement, traitement et gouvernance | Modèles disponibles. Reprise des messages en version bêta | Tester les échecs de validation, la reprise et la conservation des données |
| Lyzr Agent Studio 2.2, 22 décembre [4] | Évaluation et diffusion | Fonctionnalités mises à disposition par l’éditeur | Comparer les réponses aux cellules et aux métadonnées officielles |
| Étude comparative sur l’accessibilité des PDF, 22 décembre [5] | Diffusion | Émergente. Prépublication | Vérifier les en-têtes, l’ordre de lecture et les notes avec un lecteur d’écran |

La disponibilité générale correspond au statut annoncé par le fournisseur. Les fonctionnalités en préversion peuvent évoluer et les résultats de recherche émergents demandent à être reproduits sur les données et documents de l’institut.

## Collecte et intégration

**1. Tester l’extraction multilingue sur les documents effectivement reçus.** Simonazzi et ses collègues ont publié le rapport Villanova2 le 21 décembre. Il décrit des modèles ouverts pour l’anglais, le français, l’allemand, l’italien et l’espagnol, dont des modèles de vision-langage testés par les auteurs sur des tâches de compréhension de documents. Pour une enquête sur les dépenses des ménages ou l’intégration de formulaires administratifs numérisés, comparer l’extraction au procédé de reconnaissance optique en vigueur sur un jeu de pages autorisé. Évaluer séparément les dates, les séparateurs décimaux, les en-têtes et les codes. Conserver la référence au document et à la page pour chaque valeur extraite et transmettre les champs illisibles à un agent de contrôle. Les résultats publiés ne permettent pas d’établir la qualité sur les formulaires manuscrits ou bilingues, ni dans d’autres langues. [1]

## Traitement, contrôle et validation

**2. Rapprocher les résultats des traitements par lots avant leur intégration à la base de production.** Databricks a rendu son API asynchrone de fonctions d’IA généralement disponible le 22 décembre avec prise en charge d’`ai_decide`. Les tâches intégrées d’analyse de documents, d’extraction et de classification restent en version bêta. Sur un extrait administratif autorisé, tester avec un petit lot le rattachement de chaque proposition de code ou signalement à l’enregistrement source. Conserver les identifiants d’entrée et contrôler les effectifs, les rejets et les doublons après une relance. Appliquer en priorité les règles déterministes de plage de valeurs et de cohérence. Mesurer l’incidence des corrections proposées sur les totaux pondérés par domaine. [2]

**3. Répéter les mises à niveau et les reprises après interruption.** Anthropic a publié Claude Opus 5.6 et Sonnet 5.6 le 21 décembre. Ses notes de version décrivent plusieurs changements à prendre en compte, dont un nouveau motif d’échec pour certaines réponses structurées ou certains appels d’outils soumis à un schéma strict. Depuis le 22 décembre, une fonctionnalité en version bêta permet de reprendre certaines réponses interrompues à l’aide d’un jeton. Lorsqu’un assistant sert à maintenir des programmes de production, rejouer un jeu de tests figé sur les deux versions du modèle, vérifier que les échecs de validation du schéma arrivent aux agents chargés du contrôle, puis s’assurer qu’une reprise n’applique pas deux fois la même correction. Les notes concernant l’API Claude indiquent une conservation de 30 jours pour Opus 5.6, sauf pour les organisations admissibles au régime de non-conservation. Vérifier les conditions propres au mode de déploiement avant de traiter des données protégées. [3]

## Évaluation, publication et diffusion

**4. Évaluer les réponses d’un assistant à partir de chiffres et de métadonnées officiels.** La mise à jour d’Agent Studio du 22 décembre permet de réutiliser des jeux d’évaluation et de comparer les scores d’une exécution à l’autre. Lyzr documente plusieurs modes de création de cas de test, dont la saisie manuelle et l’import de fichiers CSV ou JSONL. Une équipe de diffusion peut partir de tableaux publiés et préciser les identifiants de tableau, chiffres, périodes de référence, territoires et unités attendus. Inclure des demandes portant sur des cellules protégées par le secret statistique ou sur des ventilations non publiées. Comparer à l’identique les chiffres et les identifiants, et faire vérifier les explications ainsi que les refus justifiés par un statisticien. [4]

**5. Vérifier les tableaux des PDF avec des utilisateurs et des technologies d’assistance.** Dans une prépublication du 22 décembre, Benjamin C. Liu a comparé un outil de balisage fondé sur la disposition des éléments de la page à des outils d’analyse de documents et à des modèles de vision-langage. L’évaluation couvrait le texte, l’ordre de lecture, les titres, les listes et les tableaux. Sur un jeu externe de 50 documents réels, la méthode proposée est restée en deçà des meilleurs outils d’analyse, principalement à cause d’erreurs dans les tableaux. Dans un bulletin de recensement ou d’enquête, tester avec un lecteur d’écran les en-têtes à plusieurs niveaux, les tableaux sur plusieurs pages et le rattachement des notes aux chiffres. Publier un tableau HTML accessible ou un fichier de données téléchargeable en complément du PDF. [5]

## Nouveaux usages dans le suivi des outils d’IA

Le répertoire accueille quinze usages vérifiés cette semaine. Un avis publié cette semaine au Kazakhstan confirme qu’AI Stat, déjà en service, constitue un canal de contact officiel.

- **Union européenne et Royaume-Uni.** La [classification des offres d’emploi en ligne du Web Intelligence Hub]({{ '/fr/suivi-outils-ia/' | relative_url }}#eurostat-wih-online-job-advertisements) contribue aux statistiques en développement qu’Eurostat publie sur la demande de spécialistes des TIC. L’ONS a documenté en 2025 l’utilisation de [ClassifAI]({{ '/fr/suivi-outils-ia/' | relative_url }}#ons-classifai) en production pour codifier les professions et l’activité économique dans deux enquêtes. [6–7]
- **Hong Kong, Chine.** Le Département du recensement et de la statistique a déployé la [codification automatique pour le recensement de 2026]({{ '/fr/suivi-outils-ia/' | relative_url }}#hk-census-2026-autocoding), avec contrôle humain des cas à risque élevé. Ses [modèles de validation des déclarations commerciales]({{ '/fr/suivi-outils-ia/' | relative_url }}#hk-trade-declaration-validation), entièrement déployés début 2024, vérifient les codes de produits et signalent les valeurs unitaires déclarées atypiques. [8–9]
- **Singapour.** Le Département de la statistique a appliqué [l’apprentissage automatique à la codification des professions et des activités au recensement de 2020]({{ '/fr/suivi-outils-ia/' | relative_url }}#singstat-census-2020-autocoding). Il a utilisé [l’IA pour traiter les justificatifs et l’apprentissage automatique pour codifier les dépenses dans l’enquête de 2023]({{ '/fr/suivi-outils-ia/' | relative_url }}#singstat-hes-2023-receipt-processing). [10–11]
- **République de Corée.** Le Recensement de la population et des logements de 2025 a eu recours à la [codification automatique des professions]({{ '/fr/suivi-outils-ia/' | relative_url }}#korea-census-2025-occupation-autocoding) en production et à un [centre de contact assisté par IA]({{ '/fr/suivi-outils-ia/' | relative_url }}#korea-census-2025-ai-contact-centre) pour répondre aux premières questions des répondants. [12–13]

- **Kazakhstan.** Le bureau utilise [l’IA pour classer les tickets de caisse fiscaux servant au calcul de l’indice des prix à la consommation]({{ '/fr/suivi-outils-ia/' | relative_url }}#kazakhstan-cpi-receipt-classification). Un avis du 24 décembre invite le public à utiliser [l’assistant AI Stat]({{ '/fr/suivi-outils-ia/' | relative_url }}#kazakhstan-ai-stat), déjà disponible. [Sanaq Myrza]({{ '/fr/suivi-outils-ia/' | relative_url }}#kazakhstan-sanaq-myrza) a accompagné les répondants au recensement agricole de 2025. [14–16]
- **Nouvelle-Zélande.** Stats NZ utilise l’apprentissage automatique pour [estimer provisoirement la migration internationale]({{ '/fr/suivi-outils-ia/' | relative_url }}#stats-nz-migration-status-model), [regrouper et apparier les produits suivis pour les prix à la consommation]({{ '/fr/suivi-outils-ia/' | relative_url }}#stats-nz-consumer-price-product-matching) et [estimer la résidence habituelle à partir des adresses administratives]({{ '/fr/suivi-outils-ia/' | relative_url }}#stats-nz-usual-residence-address). Ce dernier modèle a servi au recensement de 2023, puis a été réentraîné pour produire les estimations de population 2025. [17–18]
- **États-Unis.** Le [système de codification de l’American Community Survey]({{ '/fr/suivi-outils-ia/' | relative_url }}#us-census-acs-llm-autocoder) attribue des codes d’activité et de profession et transmet aux agents les cas sous les seuils d’acceptation. Le document de travail décrit le fonctionnement mensuel en production. [19]

## Précautions de mise en œuvre et de gouvernance

- Mener les premiers essais sur des données publiques ou synthétiques. Pour les données confidentielles, approuver le lieu de traitement et les modalités d’accès, de conservation, de suppression et de journalisation propres au déploiement. Exclure les champs confidentiels bruts des journaux d’évaluation partagés.
- Conserver la valeur d’origine ou son statut de donnée manquante, la valeur proposée, sa source et la décision de contrôle. Transmettre les valeurs illisibles pour examen. Si une imputation est nécessaire, appliquer la méthode statistique approuvée et conserver l’indicateur d’imputation.
- Mesurer les erreurs d’extraction et de codification par langue, fréquence des codes et domaine de diffusion. Avant de mettre un modèle en production, mesurer son effet sur les estimations pondérées et les catégories rares. Conserver une méthode de référence reproductible et prévoir un retour à la version précédente.
- Confier à l’organisme statistique les décisions de diffusion et de protection du secret statistique. Vérifier que les assistants respectent les restrictions d’accès et de diffusion, y compris lorsque plusieurs tableaux pourraient être combinés.

## Implications pour les instituts de statistique

Concentrer les vérifications sur les erreurs susceptibles de se répercuter sur les chiffres publiés. Les références aux pages sources aident les agents à résoudre les ambiguïtés. Les identifiants stables permettent aux équipes de traitement de rapprocher les résultats par lots. Les identifiants de tableau, les unités et les notes permettent au public de vérifier une réponse. Les équipes peuvent partager ces contrôles tout en utilisant des outils différents.

## Prochaines actions

1. Constituer un jeu annoté de formulaires ou de justificatifs multilingues, avec des numérisations de qualité variable, et fixer des critères d’acceptation pour les champs essentiels.
2. Interrompre volontairement un traitement par lots et rapprocher les résultats de la liste initiale des identifiants.
3. Rejouer une chaîne de codification ou de validation après un changement de modèle et mesurer les écarts sur les totaux pondérés.
4. Constituer un jeu d’essai à partir d’un tableau officiel, en couvrant les métadonnées, les révisions et le secret statistique.
5. Contrôler un bulletin PDF avec un lecteur d’écran et publier en complément un tableau utilisable ou un fichier de données téléchargeable.

## Sources

1. Simonazzi et al. (21 décembre 2026), [rapport technique Villanova2](https://arxiv.org/abs/2612.35911), prépublication et évaluation réalisée par les auteurs.
2. Databricks (entrée du 22 décembre 2026), [notes de version de décembre](https://docs.databricks.com/aws/en/release-notes/product/2026/december).
3. Anthropic (entrées des 21 et 22 décembre 2026), [notes de version de la plateforme Claude](https://platform.claude.com/docs/en/release-notes/overview).
4. Lyzr (22 décembre 2026), [notes de version d’Agent Studio 2.2](https://docs.lyzr.ai/enterprise/agent-studio/changelog).
5. Liu (22 décembre 2026), [étude comparative sur l’accessibilité des PDF](https://arxiv.org/abs/2612.38002), prépublication.
6. Eurostat, [métadonnées sur la demande de spécialistes des TIC dans les offres d’emploi en ligne](https://ec.europa.eu/eurostat/cache/metadata/en/isoc_sk_oja_esmsip2.htm) et [présentation du Web Intelligence Hub](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/wdn-20260326-1) (26 mars 2026).
7. ONS (décembre 2025), [bilan des travaux de modernisation des statistiques économiques](https://cy.ons.gov.uk/aboutus/ourstrategyandplans/onsimprovementplans/onseconomicstatistics/onsplanforeconomicstatisticsprogressupdatedecember2025).
8. C&SD (9 mars 2026), [présentation de la codification automatique pour le recensement de 2026](https://www.unescap.org/sites/default/d8files/event-documents/HK_Coding_classification_with_AI_StatsCafe_9Mar2026.pdf), et CESAP, [compte rendu de la mise en production](https://www.unescap.org/events/2026/asia-pacific-stats-cafe-series-coding-classification-ai).
9. C&SD, [validation des déclarations commerciales, en anglais](https://www.censtatd.gov.hk/en/dsc_2025b.html) et [en chinois](https://www.censtatd.gov.hk/tc/dsc_2025b.html).
10. Département de la statistique de Singapour, [guide sur l’IA et l’IA générative](https://assets.app.optical.gov.sg/singstat/production/published/assets/77c417e8-d82e-49b3-9e31-754fced4a38f.pdf#page=13), et auteurs du DOS, [recensement de 2020 et développement de DICE](https://knowledge.csc.gov.sg/ethos-issue-27/supercharging-statistics-with-ai/).
11. Département de la statistique de Singapour, [rapport de l’enquête sur les dépenses des ménages de 2023, traitement des données](https://www.singstat.gov.sg/files/a8aac6d0-0250-4804-bfb0-3712695cdf24.pdf#page=97).
12. Statistics Korea (décembre 2024), [déclaration officielle sur le système de classification par IA](https://www.unescap.org/sites/default/d8files/event-documents/Agenda3-Rep_Korea_CST9_11-13Dec2024.pdf#page=1), et CESAP (2026), [confirmation de l’usage au recensement de 2025](https://unstats.un.org/capacity-development/events/2026/asia-pacific-workshop/presentations/1_ESCAP_pilots_2_production.pdf#page=14).
13. Ministère des données et de la statistique de la République de Corée, [ouverture du centre de contact du recensement](https://www.mods.go.kr/board.es?act=view&bid=203&list_no=438847&mid=a10301020200) (16 octobre 2025) et [retour d’expérience sur le fonctionnement du centre](https://mods.go.kr/boardDownload.es?bid=11887&list_no=444209&seq=1#page=16) (en coréen).
14. Bureau national de statistique du Kazakhstan (6 novembre 2026), [usage des tickets de caisse fiscaux classés par IA dans l’IPC](https://stat.gov.kz/ru/news/god-tsifrovizatsii-i-ii-kak-novye-tekhnologii-menyayut-statistiku-kazakhstana/) (en russe).
15. Bureau national de statistique du Kazakhstan, [lancement d’AI Stat après la phase pilote](https://stat.gov.kz/ru/news/kazakhstan-zapustil-ai-pomoshchnika-dlya-raboty-so-statistikoy/) (4 mai 2026) et [avis au public sur les canaux de contact](https://stat.gov.kz/ru/ads/524680/) (24 décembre 2026) (en russe).
16. Kazakhstan, [présentation du recensement agricole de 2025](https://www.fao.org/media/docs/statisticslibraries/wca/chengdu--2025/d1s2-7_kazakhstan-presentation.pdf?Status=Master#page=9), diffusée par la FAO, et Bureau national de statistique, [bilan de l’usage de l’assistant du recensement](https://stat.gov.kz/news/aza-stan-statistikaly-derekterdi-ashy-ty-y-boyynsha-lemni-zdik-ondy-yna-endi/) (en kazakh).
17. Stats NZ, [registre de transparence sur l’IA](https://www.stats.govt.nz/assets/Uploads/Corporate/AI-transparency-register/Stats-NZ-Artificial-Intelligence-AI-transparency-register.xlsx) (mis à jour le 25 novembre 2026, tableur) et [modèle d’estimation provisoire de la migration](https://datainfoplus.stats.govt.nz/item/nz.govt.stats/5e88544a-a7ab-423d-8928-33ae5d346d7a/4).
18. Stats NZ, [méthode d’estimation de la résidence habituelle au recensement de 2023](https://www.stats.govt.nz/assets/Methods/Predicting-usual-residence-address-from-admin-data-in-the-2023-Census/Predicting-usual-residence-address-from-admin-data-in-the-2023-census.pdf#page=8) et [méthodologie des estimations de population 2025](https://www.stats.govt.nz/assets/Methods/Methodology-for-admin-data-based-statistics-Population-measures-2025/methodology-for-admin-data-based-statistics-population-measures-2025.pdf#page=27).
19. Bureau du recensement des États-Unis (7 décembre 2026), [méthode et suivi en production de la codification automatique dans l’American Community Survey](https://www2.census.gov/library/working-papers/2026/demo/sehsd-wp2026-23.pdf#page=15).
