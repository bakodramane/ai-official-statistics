---
layout: post
title: "L’IA au service de la statistique officielle : des documents numérisés aux tableaux accessibles"
date: 2026-12-28
author: Dramane Bako
description: "Cinq nouveautés pour lire des documents numérisés, tester les outils d’IA et publier des tableaux accessibles, ainsi que quinze exemples documentés pour le répertoire."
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

## L’essentiel de la semaine

Un ticket de caisse mal numérisé, un résultat manquant dans un lot ou un tableau qu’un lecteur d’écran lit dans le mauvais ordre peuvent tous poser problème à un institut de statistique. Les nouveautés de cette semaine offrent des pistes pour y remédier. Elles rappellent aussi l’intérêt de contrôles familiers. Peut-on retrouver la page d’où vient une valeur ? Un changement de modèle d’IA modifierait-il les estimations ? Le public peut-il utiliser le tableau publié ?

## En bref

| Évolution | À quelle étape ? | Ce qui est disponible | Que vérifier ? |
|---|---|---|---|
| Rapport technique Villanova2, 21 décembre [1] | Lecture de formulaires et de justificatifs numérisés | Modèles ouverts, testés par les auteurs | Quels champs sont lus correctement selon la langue et la présentation du formulaire ? |
| Mise à jour du traitement par lots de Databricks, 22 décembre [2] | Traitement et contrôle des données | L’interface de programmation est disponible. Les fonctions intégrées de lecture et de classification sont encore à l’essai | Chaque résultat correspond-il à un enregistrement de départ ? |
| Sorties de Claude 5.6, 21–22 décembre [3] | Mise à jour des outils utilisés en production | Deux modèles sont disponibles. La reprise des réponses interrompues reste à l’essai | Que se passe-t-il si une réponse échoue à un contrôle ou s’interrompt ? Combien de temps les données sont-elles conservées ? |
| Lyzr Agent Studio 2.2, 22 décembre [4] | Évaluation des assistants qui répondent aux questions sur les statistiques | L’éditeur a ajouté des moyens de répéter et de comparer les tests | Les réponses reprennent-elles les bons chiffres, périodes et unités ? |
| Étude sur l’accessibilité des PDF, 22 décembre [5] | Diffusion de tableaux accessibles | Premiers résultats diffusés dans une prépublication | Un lecteur d’écran associe-t-il chaque chiffre aux bons en-têtes et aux bonnes notes ? |

Les indications de disponibilité correspondent à ce que les éditeurs ont mis à disposition. Testez les outils sur des exemples tirés de vos propres travaux avant de les utiliser en production.

## Collecte et intégration

**1. Vérifier comment l’IA lit les formulaires que vous recevez.** Un modèle capable de lire des images et du texte peut aider à convertir des formulaires ou des tickets de caisse numérisés en données. Dans leur rapport Villanova2 du 21 décembre, Simonazzi et ses collègues présentent des modèles ouverts qui couvrent l’anglais, le français, l’allemand, l’italien et l’espagnol. Si votre institut souhaite en tester un, prenez un petit échantillon de documents dont l’usage est autorisé, par exemple des tickets recueillis lors d’une enquête sur les dépenses des ménages. Comparez les résultats avec ceux de votre méthode actuelle de reconnaissance de texte. Vérifiez séparément les dates, les séparateurs décimaux, les en-têtes de tableau et les codes. Gardez la référence à la page d’origine et confiez les valeurs ambiguës à un agent de contrôle. Prévoyez des tests propres aux formulaires manuscrits, aux formulaires bilingues et aux autres langues. [1]

## Traitement, contrôle et validation

**2. Vérifier que chaque résultat correspond à un enregistrement de départ.** Le 22 décembre, Databricks a généralisé l’accès à son interface de traitement par lots pour les fonctions d’IA. Le traitement par lots permet d’envoyer un groupe d’enregistrements et de récupérer les résultats plus tard. Les outils intégrés de lecture de documents, d’extraction de champs et de classification restent à l’essai. Si vous testez cette méthode sur des données administratives dont l’usage est autorisé, conservez les identifiants d’origine pour rattacher chaque code proposé ou valeur signalée au bon enregistrement. Après une relance, repérez les résultats manquants, rejetés ou en double. Appliquez d’abord vos contrôles habituels de cohérence et de valeurs admissibles. Vérifiez ensuite si les corrections proposées modifient les totaux pondérés des groupes pour lesquels vous publiez des résultats. [2]

**3. Refaire les mêmes tests avant et après une mise à jour du modèle.** Anthropic a publié Claude Opus 5.6 et Sonnet 5.6 le 21 décembre. Les nouvelles versions peuvent signaler certains échecs différemment lorsqu’un programme attend une réponse dans un format précis. Depuis le 22 décembre, une fonction à l’essai permet aussi de reprendre certaines réponses interrompues. Si votre équipe se sert d’un assistant de programmation pour maintenir ses programmes statistiques, exécutez les mêmes tests avec l’ancienne et la nouvelle version. Vérifiez que les échecs sont signalés à la personne chargée du contrôle et qu’une reprise ne risque pas d’appliquer deux fois la même modification. Pour l’interface de programmation directe de Claude, les notes d’Anthropic indiquent une conservation de 30 jours pour Opus 5.6, sauf pour les organismes admissibles à l’option de non-conservation. Vérifiez les conditions qui s’appliquent à votre configuration avant d’utiliser des informations confidentielles. [3]

## Évaluation, publication et diffusion

**4. Comparer les réponses de l’assistant avec un tableau que vous publiez déjà.** La mise à jour de Lyzr du 22 décembre permet de réutiliser les mêmes questions et de comparer les résultats d’un test à l’autre. Vous pouvez saisir les questions à la main ou les importer depuis un fichier, par exemple au format CSV. Partez d’un tableau publié. Pour chaque question, notez le chiffre attendu, l’identifiant du tableau, la période, le territoire et l’unité. Demandez aussi des chiffres couverts par le secret statistique ou des ventilations que votre institut ne publie pas. Vous pouvez comparer automatiquement les chiffres et les identifiants. Demandez à un statisticien de relire les explications et de vérifier que l’assistant traite correctement les demandes portant sur des données protégées. [4]

**5. Écouter comment un lecteur d’écran lit un tableau publié.** Dans une prépublication du 22 décembre, Benjamin C. Liu a comparé un outil qui repère les titres, les listes et les tableaux selon leur position dans un PDF à d’autres outils de lecture de documents. L’étude a aussi examiné l’ordre de lecture. Sur un ensemble de 50 documents réels, la méthode proposée a obtenu des résultats inférieurs à ceux des meilleurs outils, principalement à cause d’erreurs dans les tableaux. Prenez un bulletin de recensement ou d’enquête avec des en-têtes à plusieurs niveaux, un tableau qui se poursuit sur une autre page et des notes associées à certains chiffres. Écoutez comment un lecteur d’écran restitue chaque élément. Un tableau accessible sur le web ou un fichier de données téléchargeable, proposé avec le PDF, offre au public un autre moyen d’utiliser les chiffres. [5]

## Nouveaux usages dans le suivi des outils d’IA

Nous avons ajouté quinze exemples documentés d’utilisation de l’IA par des organismes statistiques. Au Kazakhstan, un avis publié cette semaine confirme qu’AI Stat, disponible depuis mai, est un moyen officiel de contacter le bureau.

- **Union européenne et Royaume-Uni.** La [classification des offres d’emploi en ligne du Web Intelligence Hub]({{ '/fr/suivi-outils-ia/' | relative_url }}#eurostat-wih-online-job-advertisements) contribue aux statistiques en développement qu’Eurostat publie sur la demande de spécialistes des TIC. L’ONS a documenté en 2025 l’utilisation de [ClassifAI]({{ '/fr/suivi-outils-ia/' | relative_url }}#ons-classifai) en production pour codifier les professions et l’activité économique dans deux enquêtes. [6–7]
- **Hong Kong, Chine.** Le Département du recensement et de la statistique a déployé la [codification automatique pour le recensement de 2026]({{ '/fr/suivi-outils-ia/' | relative_url }}#hk-census-2026-autocoding), avec contrôle humain des cas à risque élevé. Ses [modèles de validation des déclarations commerciales]({{ '/fr/suivi-outils-ia/' | relative_url }}#hk-trade-declaration-validation), entièrement déployés début 2024, vérifient les codes de produits et signalent les valeurs unitaires déclarées atypiques. [8–9]
- **Singapour.** Le Département de la statistique a appliqué [l’apprentissage automatique à la codification des professions et des activités au recensement de 2020]({{ '/fr/suivi-outils-ia/' | relative_url }}#singstat-census-2020-autocoding). Il a utilisé [l’IA pour traiter les justificatifs et l’apprentissage automatique pour codifier les dépenses dans l’enquête de 2023]({{ '/fr/suivi-outils-ia/' | relative_url }}#singstat-hes-2023-receipt-processing). [10–11]
- **République de Corée.** Le Recensement de la population et des logements de 2025 a eu recours à la [codification automatique des professions]({{ '/fr/suivi-outils-ia/' | relative_url }}#korea-census-2025-occupation-autocoding) en production et à un [centre de contact assisté par IA]({{ '/fr/suivi-outils-ia/' | relative_url }}#korea-census-2025-ai-contact-centre) pour répondre aux premières questions des répondants. [12–13]
- **Kazakhstan.** Le bureau utilise [l’IA pour classer les tickets de caisse fiscaux servant au calcul de l’indice des prix à la consommation]({{ '/fr/suivi-outils-ia/' | relative_url }}#kazakhstan-cpi-receipt-classification). Un avis du 24 décembre invite le public à utiliser [l’assistant AI Stat]({{ '/fr/suivi-outils-ia/' | relative_url }}#kazakhstan-ai-stat), déjà disponible. [Sanaq Myrza]({{ '/fr/suivi-outils-ia/' | relative_url }}#kazakhstan-sanaq-myrza) a accompagné les répondants au recensement agricole de 2025. [14–16]
- **Nouvelle-Zélande.** Stats NZ utilise l’apprentissage automatique pour [estimer provisoirement la migration internationale]({{ '/fr/suivi-outils-ia/' | relative_url }}#stats-nz-migration-status-model), [regrouper et apparier les produits suivis pour les prix à la consommation]({{ '/fr/suivi-outils-ia/' | relative_url }}#stats-nz-consumer-price-product-matching) et [estimer la résidence habituelle à partir des adresses administratives]({{ '/fr/suivi-outils-ia/' | relative_url }}#stats-nz-usual-residence-address). Ce dernier modèle a servi au recensement de 2023, puis a été réentraîné pour produire les estimations de population 2025. [17–18]
- **États-Unis.** Le [système de codification de l’American Community Survey]({{ '/fr/suivi-outils-ia/' | relative_url }}#us-census-acs-llm-autocoder) attribue des codes d’activité et de profession et confie aux agents les cas où le code proposé est en dessous du seuil d’acceptation. Le document de travail explique comment le système est utilisé chaque mois. [19]

## Protéger les données et contrôler la qualité

- Commencez par des données publiques ou simulées. Avant d’utiliser des données confidentielles, convenez du lieu de traitement, des personnes autorisées à y accéder, de la durée de conservation, des modalités de suppression et des informations à consigner. Écartez les valeurs confidentielles des journaux de test partagés.
- Conservez la valeur initiale ou son statut de donnée manquante, ainsi que la valeur proposée, sa source et la décision de contrôle. Confiez les valeurs ambiguës à un agent. Si une imputation est nécessaire, appliquez la méthode approuvée par l’institut et signalez les valeurs imputées.
- Mesurez les erreurs de lecture et de codification selon la langue, la fréquence des codes et le groupe étudié. Avant la mise en production d’un modèle, comparez les estimations pondérées et les résultats des catégories rares. Gardez une trace reproductible des résultats de la méthode précédente et la possibilité d’y revenir.
- Laissez à l’institut les décisions de diffusion et de protection du secret statistique. Vérifiez qu’un assistant respecte les droits d’accès et ne révèle pas de chiffres protégés, y compris si un utilisateur combine des réponses tirées de plusieurs tableaux.

## Recommandations pour les instituts de statistique

Si votre institut souhaite tester l’une de ces pistes, commencez par une tâche dont votre équipe sait déjà contrôler les résultats. Choisissez-la en fonction des erreurs ou des retards que vous rencontrez dans vos travaux.

1. **Pour les équipes qui traitent des documents numérisés**, comparez les résultats obtenus sur un petit échantillon de formulaires ou de tickets aux valeurs vérifiées par des agents. Prévoyez plusieurs langues et quelques numérisations de mauvaise qualité. Fixez à l’avance le niveau d’exactitude attendu pour les champs essentiels.
2. **Pour les équipes de traitement des données**, interrompez un petit lot d’essai, puis relancez-le. Utilisez les identifiants d’origine pour repérer les résultats manquants ou en double.
3. **Pour les équipes chargées des outils de codification ou de validation**, traitez les mêmes enregistrements avec l’ancienne et la nouvelle version du modèle. Comparez les totaux pondérés et examinez les écarts avant d’adopter la nouvelle version.
4. **Pour les équipes qui évaluent un assistant d’IA**, partez d’un seul tableau officiel. Posez des questions qui permettent de vérifier que l’assistant utilise les bonnes unités, reprend les chiffres révisés et respecte les règles de confidentialité.
5. **Pour les équipes de diffusion**, écoutez un bulletin PDF avec un lecteur d’écran. Vérifiez que les chiffres sont lus avec le bon en-tête et la bonne note, puis proposez aussi un tableau web accessible ou un fichier de données téléchargeable.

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
