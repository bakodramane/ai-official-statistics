---
layout: post
title: "AI for official statistics: tracing results back to their sources"
date: 2026-12-07
author: Dramane Bako
description: "Five developments on census geography, document extraction, classification skills and access to statistical tables and metadata."
lang: en
translation_key: weekly-ai-update-2026-12-07
permalink: /2026/12/07/ai-statistics-source-traceability/
categories: [AI, Survey Research, Weekly Update]
tags: [AI, surveys, official-statistics, administrative-data]
coverage_period: "30 November–7 December 2026, with a 26 November release"
source_count: "8 source links"
why_it_matters: "A wrong geographic code, a misread unit or an outdated revision note can alter a statistic or its interpretation."
practical_action: "Select one statistical output and trace it back to the source document, the rules used to process it and the version of the published table."
last_updated: 2026-12-07
---

## Executive summary

Five developments show where statistical offices can test whether AI-assisted results stay traceable. A UN census workshop put geospatial readiness and machine-readable metadata on the agenda. Google previewed two ways to check extracted fields against recognised text, and BharatGen released a model that can propose values directly from scanned documents. A regional training course presents methods for comparing classifiers. Azure Databricks made it generally available to query catalogued files alongside structured data, giving dissemination teams a way to test whether an answer cites the correct table and revision. [1–5]

## At a glance

| Development | Lifecycle stage | Maturity | Practical use |
|---|---|---|---|
| UN session on AI and the census, 4 December | Design, collection, integration | Emerging practice, documented programme | Flag suspect enumeration-area assignments [1] |
| Configurable grounding in Google Document AI, 30 November | Capture, editing, validation | Private preview, access by allowlist | Compare strict and relaxed checks against scanned registers [2] |
| BharatGen Patram 1.5, 26 November | Capture, cleaning, coding | Emerging, released open-weight model | Route unclear fields on mixed-language forms to review [3] |
| SIAP–ADB machine-learning course, scheduled from 7 December | Coding, processing, evaluation | Published training programme | Compare occupation or industry classifiers [4] |
| Azure Databricks Genie file analysis, 4 December | Analysis, reporting, dissemination | Stable vendor feature, generally available | Query published tables together with their revision notes [5] |

## Design, collection and integration

**1. Test census geography against an independently checked sample.** The UN Statistics Division and the UN Economic and Social Commission for Asia and the Pacific (ESCAP) scheduled a joint session on GeoAI for population and housing censuses at their Bangkok workshop. The agenda also covers responsible AI and making official data and metadata discoverable by automated tools. For a census office, one application is to flag uncertain links between address records and enumeration areas before fieldwork. Have a cartographer or field team verify a sample of flagged and unflagged links. Compare incorrect and unmatched assignments by settlement type, and track the effect on enumeration-area counts and apparent coverage. The programme records the topics planned for the session. Estimates of operational gains would require country-level evidence. [1]

## Capture, editing and coding

**2. Compare exact and relaxed checks on scanned records.** Google Cloud's 30 November release note describes configurable grounding for its Document AI custom extractor. The setup guide specifies a private preview. Strict grounding requires an exact match with optical character recognition (OCR) text, while the relaxed option allows minor differences. Compare both on approved registry extracts, using double-keyed fields as the reference. Measure false acceptances and referrals separately for identifiers, dates and amounts. A strict match can still reproduce an OCR error, so verify sensitive discrepancies against the page image. [2]

**3. Test when a document model abstains.** BharatGen released Patram 1.5, a seven-billion-parameter vision-language model with downloadable weights. Its authors describe extraction from document images and deliberate abstention when evidence is unclear. Test that behaviour on blurred forms, genuinely blank fields and low-frequency scripts. In an agricultural survey, a missing plot area should enter the usual query or imputation workflow with its status recorded. A wrongly extracted area may look plausible, so check the effect on weighted totals as well as field-level accuracy. The developer's benchmark provides a starting point for local testing. [3]

**4. Turn machine-learning training into a coding comparison.** The Statistical Institute for Asia and the Pacific (SIAP) and the Asian Development Bank (ADB) scheduled an online course from 7 December 2026 to 22 January 2027. Its concept note covers classification and comparison with classical approaches, with reproducible R materials and supplementary Python resources. Use the programme as a template for an internal exercise. Compare a model with the current rules or dictionary on independently adjudicated survey responses. Track error for rare industry codes, the share referred to manual coding and the effect of disagreement on weighted estimates. [4]

## Analysis, reporting and dissemination

**5. Test answers against the correct table and vintage.** Azure Databricks made file analysis in Unity Catalog volumes generally available for Genie Agents on 4 December. It lets staff ask questions across indexed documents and structured data, with availability rolling out in stages. For a small pilot, attach public methodology and revision notes to a published table and ask for the latest and prior estimates by geography and reference period. Score numeric accuracy, unit, table version and whether the cited passage supports the answer. Include suppressed cells and questions with no published answer in the test. [5]

## Implementation and governance cautions

- Use synthetic, public or otherwise approved files for early trials. Review permitted use, hosting location, retention and access to source documents and generated logs before processing identifiable records.
- Version the source image or table, code list, extraction rules and model. Record the reason for each override, who approved it and whether the value was observed, corrected or imputed.
- Set thresholds for acceptance and human review before testing. Evaluate results by language, geography, document quality and statistical domain, and maintain a fallback for feature changes or quality failures.

## Implications for statistical offices

A pilot should have both a technical measure and a measure tied to the official output. A census team can pair geographic match accuracy with the distribution of unmatched addresses across enumeration areas. A processing team can pair field accuracy with the effect on weighted totals. For dissemination, a correct value should travel with the source table, reference period, unit and revision status so users can verify what the number represents.

## Next actions

1. Audit a sample of flagged and unflagged census address links, including informal and rural settlements.
2. Build a double-keyed test set of approved document images and compare both extraction approaches with the current workflow.
3. Rerun one survey coding batch against an adjudicated reference set, recording rare-code error and reviewer workload.
4. Test a table-and-metadata assistant on revisions, units, unavailable figures and suppressed cells before any wider release.

## Sources

1. ESCAP (4 December 2026), [CST10 associated event on AI and official statistics](https://www.unescap.org/events/2026/cst10-associated-event-ai-and-official-statistics). UN Statistics Division and ESCAP (30 November–4 December 2026), [geostatistical workshop programme, including the GeoAI census session](https://www.un.org/globalgeospatial/sites/default/files/2026-11/EGISGI_Agenda_Bangkok_Workshop%20%2826%20Nov%29_0.pdf#page=11).
2. Google Cloud (30 November 2026), [Document AI release notes](https://docs.cloud.google.com/document-ai/docs/release-notes) and [processor grounding guide](https://docs.cloud.google.com/document-ai/docs/ce-grounding).
3. BharatGen (26 November 2026), [Patram 1.5 release announcement](https://bharatgen.com/blogs/introducing-patram-1-5/) and [model card](https://huggingface.co/bharatgenai/Patram1.5-7B).
4. ESCAP–SIAP and ADB (7 December 2026–22 January 2027), [Machine Learning for Official Statistics and SDG Indicators, course concept note](https://www.unsiap.or.jp/sites/default/files/doc/2026-11/ConceptNote-MLOS.pdf).
5. Microsoft Learn (4 December 2026), [Azure Databricks AI/BI and Genie One release notes](https://learn.microsoft.com/en-us/azure/databricks/ai-bi/release-notes/2026).
