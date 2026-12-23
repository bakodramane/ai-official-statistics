---
layout: post
title: "Le droit d’être compté : l’IA peut-elle parler au nom des personnes qui n’ont jamais été enquêtées ?"
date: 2026-12-23
author: Dramane Bako
description: "Les répondants synthétiques interrogent la distinction entre représentation statistique et voix artificielles. Quelles preuves et quelles garanties pour la statistique officielle ?"
lang: fr
translation_key: perspectives-right-to-be-counted-2026-12-23
permalink: /fr/2026/12/23/droit-etre-compte-repondants-synthetiques/
rubric: perspectives
categories: [IA, Perspectives, Statistique officielle]
tags: [IA, statistique-officielle, enquêtes, répondants-synthétiques, gouvernance]
---

Imaginons une enquête agricole nationale dans laquelle il est difficile de joindre les exploitants de villages isolés. Un système d'intelligence artificielle (IA) reçoit les profils des non-répondants et génère des réponses plausibles sur leur accès à l'irrigation, au matériel agricole et au crédit. Le fichier de données paraît complet. Les estimations peuvent être produites dans les délais et une nouvelle opération de collecte, coûteuse, pourrait sembler superflue.

Mais l'enquête a-t-elle réellement permis d'apprendre quelque chose de nouveau sur ces exploitants ?

Ce scénario est hypothétique : il ne décrit pas un programme statistique officiel existant. Il illustre toutefois une tension de plus en plus pertinente à mesure que les grands modèles de langage (LLM) sont utilisés pour simuler des réponses humaines : **les personnes les plus difficiles à joindre peuvent aussi être celles que les informations dont disposent les modèles d'IA représentent le moins bien.**

## Qu'est-ce qu'un répondant synthétique ?

Un répondant synthétique est un profil fictif dont les réponses à un questionnaire sont générées par un modèle plutôt que fournies par une personne ou un ménage réel. On peut demander à un LLM d'adopter certaines caractéristiques, telles que l'âge, la profession, le lieu de résidence ou le niveau d'instruction, puis de répondre comme s'il appartenait à cette population.

Il convient de distinguer cette approche de plusieurs pratiques statistiques, établies ou émergentes :

- **La simulation et le prétest des questionnaires :** créer des réponses hypothétiques pour tester la formulation des questions, les filtres et les règles de traitement.
- **L'imputation statistique ou l'estimation fondée sur un modèle :** s'appuyer sur des informations observées et des hypothèses explicites pour estimer des valeurs manquantes ou des paramètres de population, avec une validation et une évaluation appropriées de l'incertitude.
- **Les microdonnées synthétiques destinées à la recherche ou à la protection de la confidentialité :** produire des enregistrements artificiels reproduisant certaines propriétés d'un fichier réel, sans les assimiler à de véritables répondants ni présumer qu'ils peuvent être diffusés sans risque.
- **Le codage assisté par l'IA :** utiliser un modèle pour classer une réponse authentique, et non pour l'inventer.

La distinction porte non seulement sur la technologie, mais aussi sur la nature de l'information produite. Une réponse générée par un modèle peut être utile pour tester un dispositif statistique sans pour autant constituer une preuve de ce qu'une personne pense ou vit.

## Que nous disent les travaux de recherche ?

Les premiers travaux invitaient à un optimisme prudent. Argyle et ses collègues [1] ont montré que GPT-3, conditionné par des profils sociodémographiques issus d'enquêtes américaines, pouvait reproduire certaines tendances d'opinion politique au sein de sous-groupes. Ces résultats suggéraient que les modèles de langage pouvaient restituer des informations utiles sur certaines populations dans des contextes précis.

Toutefois, reproduire des tendances agrégées ne revient pas à reproduire fidèlement la population sous-jacente. Bisbee et ses collègues [2] ont observé que les réponses générées par des LLM pouvaient présenter des moyennes proches de celles des répondants réels, mais une variabilité plus faible et des résultats de régression différents. Les résultats variaient également selon les consignes données au modèle et au fil du temps.

Des travaux plus récents confortent cette distinction. En septembre 2026, le Pew Research Center a comparé des réponses générées par l'IA à celles de trois vagues de son American Trends Panel, couvrant près de 300 questions. Les estimations issues de l'IA s'écartaient en moyenne d'environ 12 points de pourcentage, en valeur absolue, des estimations issues des enquêtes auprès de personnes réelles [3]. Cette étude portait sur l'opinion publique aux États-Unis, et non sur les enquêtes agricoles ou auprès des ménages à l'échelle mondiale. Elle illustre néanmoins l'ampleur des erreurs que des réponses apparemment convaincantes peuvent dissimuler.

Une revue exploratoire de 58 études, publiée en décembre 2026, souligne que la capacité des LLM à reproduire des tendances agrégées varie fortement selon les applications et que leur validité à l'échelle individuelle reste problématique [4]. Une autre étude exploratoire, diffusée sous forme de prépublication, a constaté que des méthodes classiques d'imputation obtenaient de meilleurs résultats pour certaines tâches d'évaluation [5]. Ce résultat est préliminaire et ne permet pas de conclure à la supériorité systématique d'une méthode.

Les connaissances disponibles justifient donc l'expérimentation en conditions contrôlées. Elles n'établissent pas que les répondants synthétiques puissent remplacer de façon fiable les observations humaines dans tous les domaines statistiques, pays ou groupes de population.

## Quand la représentation devient une illusion

La statistique officielle repose sur la relation entre la population cible, les sources d'information et les méthodes d'estimation. Les répondants synthétiques risquent de brouiller cette relation de plusieurs manières.

| Enjeu statistique | Conséquence possible |
| --- | --- |
| Couverture et sélection | Générer des enregistrements pour un groupe insuffisamment couvert ne permet pas d'établir son effectif réel ni de vérifier que ses caractéristiques sont fidèlement représentées. |
| Non-réponse | Des réponses simulées plausibles peuvent masquer les différences systématiques entre répondants et non-répondants plutôt que les corriger. |
| Mesure | L'interprétation d'une question par un LLM peut différer de celle des personnes interrogées, selon leur langue, leurs institutions et leur contexte social. |
| Distributions conjointes | Des totaux marginaux corrects ne garantissent pas la justesse des relations entre variables, par exemple entre la taille de l'exploitation, le sexe de l'exploitant et l'accès au crédit. |
| Incertitude | Les tirages répétés d'un modèle peuvent augmenter la taille apparente du fichier sans apporter de nouvelles observations indépendantes ; leur variabilité ne mesure pas à elle seule toute l'incertitude statistique. |

Prenons l'exemple hypothétique d'un échantillon probabiliste de 1 000 exploitations éligibles, dont 800 répondent et 200 ne répondent pas. Générer 200 questionnaires synthétiques permettrait de compléter le fichier, mais le taux de réponse réel ne passerait pas de 80 % à 100 %. Une imputation valide peut contribuer à traiter les données manquantes, à condition de reposer sur une méthode justifiée et une évaluation appropriée des biais et de l'incertitude. Les questionnaires artificiels ne constituent pas de nouvelles observations de terrain.

Le problème pourrait être particulièrement marqué là où l'on a besoin de statistiques précisément parce que l'information est rare. Un modèle peut reproduire des descriptions courantes d'une communauté agricole tout en ignorant les transformations liées à une sécheresse récente, à un conflit, à une politique locale ou à une nouvelle source de revenus.

## Le droit d'être compté, c'est aussi le droit d'être représenté sur la base de faits

L'expression « droit d'être compté » est employée ici comme un principe normatif, et non comme l'affirmation d'un droit juridiquement reconnu partout. Elle ne signifie pas non plus que chaque personne doive être directement interrogée. L'échantillonnage probabiliste, les données administratives, la télédétection et les méthodes d'estimation fondées sur des modèles dûment validés peuvent tous fournir des informations utiles sur des personnes qui n'ont jamais participé à une enquête donnée.

Les Principes fondamentaux de la statistique officielle des Nations Unies reconnaissent que les organismes statistiques peuvent recourir à différentes sources de données en tenant compte de la qualité, de l'actualité, des coûts et de la charge imposée aux répondants [6]. Ils insistent également sur les méthodes professionnelles, la transparence et la confidentialité.

La question éthique est de savoir si un organisme statistique dispose d'un fondement empirique suffisant pour représenter une population, y compris les personnes qui n'ont pas fait l'objet d'une observation directe. Un profil synthétique ne constitue pas, à lui seul, un tel fondement. L'absence d'une personne dans un fichier de données ne saurait non plus autoriser à substituer à son vécu le récit qu'en fait un modèle.

Il en va de la responsabilité des institutions envers le public. Lorsque les informations générées ne peuvent plus être distinguées des observations, les utilisateurs ne peuvent déterminer si l'évolution d'un indicateur reflète une transformation de la société ou une modification du modèle de production statistique.

## Trois statuts pour mieux documenter les données

Les organismes statistiques pourraient adopter un cadre simple de documentation de la provenance et du statut des informations.

| Statut de l'information | Exemples | Éléments à documenter |
| --- | --- | --- |
| **Observée ou enregistrée** | Réponses aux enquêtes, données administratives, mesures de capteurs | Source, couverture, date de collecte et limites de mesure connues. |
| **Estimée** | Estimations pondérées, valeurs imputées, estimations sur petits domaines | Estimateur, données observées utilisées, hypothèses, validation et incertitude. |
| **Générée par l'IA** | Profils simulés, réponses artificielles aux questionnaires | Modèle et version, données de conditionnement, usage prévu et limites. |

Ces catégories peuvent se combiner : une valeur générée par l'IA et utilisée dans une procédure d'imputation validée devrait être identifiée à la fois comme générée, du point de vue de sa provenance, et comme estimée, du point de vue de son utilisation statistique. La provenance devrait être conservée au niveau pertinent : enregistrement, variable, estimation ou fichier diffusé.

## Où les organismes statistiques devraient-ils fixer les limites ?

Le rapport de l'AAPOR sur l'intégration responsable de l'IA dans les enquêtes [7] et le cadre de la CEE-ONU pour une IA responsable au service de la statistique officielle [8] constituent des points de départ utiles. Dans le prolongement de leur approche axée sur l'évaluation, les risques et la responsabilité, trois niveaux d'utilisation méritent d'être envisagés.

**1. Encourager les usages contrôlés hors production.** Les répondants synthétiques peuvent faciliter le test des filtres d'un questionnaire, repérer des formulations potentiellement ambiguës, servir à la formation des enquêteurs à partir de scénarios fictifs et permettre de tester les chaînes de traitement. Ces applications sont complémentaires ; elles ne doivent pas se substituer aux entretiens cognitifs ni aux prétests de terrain auprès de la population cible réelle.

**2. Autoriser la recherche sur l'estimation assistée par l'IA sous conditions strictes.** Lorsqu'un modèle propose des imputations ou d'autres estimations, comparer ses performances à celles des méthodes statistiques établies sur des observations indépendantes ou réservées à la validation. Évaluer les biais, les distributions conjointes, les performances par sous-groupe, la stabilité dans le temps et l'espace, ainsi que l'effet des hypothèses sur les mécanismes de données manquantes. Un test concluant sur des observations masquées aléatoirement ne démontre pas la validité de la méthode en cas de non-réponse systématique. Protéger les informations confidentielles et quantifier l'incertitude en tenant compte du plan de sondage et de l'estimateur.

**3. Ne pas assimiler les populations synthétiques à des preuves empiriques.** Un organisme statistique ne devrait pas traiter un ensemble de répondants générés artificiellement comme un échantillon observé ni en faire l'unique fondement empirique d'une estimation officielle de population. Toute proposition future d'utilisation de telles informations en production devrait faire l'objet d'une validation empirique indépendante, reposer sur une méthodologie statistique transparente et formellement approuvée, et être clairement expliquée aux utilisateurs.

Une première mesure concrète consiste à recenser les points d'entrée des données générées par l'IA dans les systèmes statistiques et à en assurer la traçabilité. On évitera ainsi qu'un outil utile pour les tests ne devienne discrètement une source non validée d'indicateurs officiels.

## Conclusion

Les répondants synthétiques présentent un attrait certain dans un contexte de hausse des coûts de collecte, de baisse des taux de réponse dans certaines situations et de demande croissante de données actualisées. L'IA offre de réelles possibilités d'améliorer les opérations d'enquête et d'explorer de nouvelles méthodes d'estimation.

Toutefois, les gains d'efficacité statistique ne devraient pas se faire au détriment du lien empirique entre un indicateur et les personnes qu'il est censé décrire. L'enjeu n'est pas de savoir si l'IA peut produire une réponse plausible, mais si le résultat statistique peut être étayé par des faits.

**Être représenté dans un fichier de données ne signifie pas que cette représentation repose sur des faits.**

## Références

1. Argyle, L. P. et al. (2023). [Out of One, Many: Using Language Models to Simulate Human Samples](https://doi.org/10.1017/pan.2023.2). *Political Analysis*, 31(3), 337–351.
2. Bisbee, J. et al. (2024). [Synthetic Replacements for Human Survey Data? The Perils of Large Language Models](https://doi.org/10.1017/pan.2024.5). *Political Analysis*, 32(4), 401–416.
3. Pew Research Center (30 septembre 2026). [Can AI Stand In for Human Survey-Takers? Not Really](https://www.pewresearch.org/data-labs/2026/09/30/can-ai-stand-in-for-human-survey-takers-not-really/).
4. Goyanes, M. (2026). [Using large language models to generate synthetic respondents in survey research: a scoping review of applications, validity, and methodological challenges](https://www.frontiersin.org/journals/research-metrics-and-analytics/articles/10.3389/frma.2026.1995393/full). *Frontiers in Research Metrics and Analytics*.
5. Leger, P. et al. (2026). [Auditing the Validity of LLM-Generated Survey Responses: An Exploratory Evaluation of Nonresponse, Respondent Linkage, and Calibration](https://arxiv.org/abs/2612.09959). Prépublication arXiv (non évaluée par les pairs).
6. Nations Unies (2014). [Principes fondamentaux de la statistique officielle](https://unstats.un.org/fpos/).
7. American Association for Public Opinion Research (AAPOR) (2026). [Responsible AI Integration in Survey Research](https://aapor.org/wp-content/uploads/2026/05/Responsible-AI-Integration-In-Survey-Research.pdf). Rapport du groupe de travail.
8. CEE-ONU (2025). [Responsible AI for Official Statistics Framework](https://unece.org/statistics/documents/2025/10/reports/responsible-ai-official-statistics-framework).

*À lire également : [Le paradoxe de l’autonomie : les agents d’IA peuvent-ils renforcer l’indépendance statistique sans la compromettre ?]({{ '/fr/2026/12/16/paradoxe-autonomie-statistique-officielle/' | relative_url }})*
