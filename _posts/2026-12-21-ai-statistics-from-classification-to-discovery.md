---
layout: post
title: "AI for official statistics: from classification to data discovery"
date: 2026-12-21
author: Dramane Bako
description: "Five developments on measuring AI adoption, reviewing statistical processing and helping AI assistants find official tables, plus seven documented uses for the tracker."
lang: en
translation_key: weekly-ai-update-2026-12-21
permalink: /2026/12/21/ai-statistics-from-classification-to-discovery/
categories: [AI, Survey Research, Weekly Update]
tags: [AI, surveys, official-statistics, administrative-data]
coverage_period: "14–20 December 2026"
source_count: "16 sources"
last_updated: 2026-12-21
toc: true
---

## Executive summary

Idescat now offers a public route for AI assistants to query Catalonia’s official statistics. Eurostat’s enterprise and household ICT releases show why even closely related AI indicators need their own definitions and denominators. Two commercial releases suggest practical ways to test model-assisted coding and data editing, and Anthropic’s monthly usage series illustrates why changing classifiers can require reprocessing historical data. For statistical offices, the immediate priorities are to keep table identifiers attached to published figures and test model errors where they can change weighted estimates.

## At a glance

| Development | Statistical lifecycle stage | Maturity | Practical test |
|---|---|---|---|
| Eurostat’s 2026 AI-use releases, 15 and 17 December [1] | Design, collection, analysis | Published official statistics | Check that respondents distinguish use, frequency and purpose |
| Gemini Decision 2, 15 December [2] | Processing, coding, validation | API available in Google AI Studio. Public preview in Gemini for business | Check rare-code recall and calibrate referral thresholds |
| Mistral Workflows, 17 December [3] | Integration, editing, validation | Generally available vendor orchestration | Replay an edit after a failed step and verify that it is applied only once |
| Anthropic Economic Index update, 15 December [4] | Analysis, reporting | Published experimental series from vendor data | Recode an overlap period and quantify the break |
| Idescat’s AI tools section, 18 December [5] | Dissemination | Public server and plug-in. Experimental WebMCP | Verify table, period, unit and geography in each answer |

## Design and collection

**1. Keep survey concepts and denominators visible.** Eurostat reported that 32.5% of EU enterprises in the covered industries with at least 10 persons employed, including self-employed persons, used AI technologies in 2026. A separate household ICT release found that 47.9% of individuals aged 16–74 used generative AI tools in the previous three months. The releases cover different populations and technologies. An office adding questions to a business or household survey can test whether respondents count embedded AI features, work and personal use, and one-off trials consistently. Publish the exact question, eligible population and reference period alongside each estimate. [1]

## Processing, integration and validation

**2. Use model scores to refer uncertain codes.** Gemini Decision 2 accepts fixed questions and returns scores for options over inputs including text and PDFs. On approved test material, ask it to score a shortlist of industry codes for free-text establishment descriptions. Compare it with the current coding procedure, using a labelled set that includes rare activities, regional terms and ambiguous descriptions. Calibrate scores on held-out examples before using them to decide which cases to refer. Check the effect of coding errors on published totals by industry. [2]

**3. Keep data edits reproducible across approvals and retries.** Mistral moved Workflows to general availability. The release documents human approval pauses, resumption after a failed step and audit logs. In a rehearsal on a synthetic administrative extract, run deterministic edit rules first, then route ambiguous records for review. Keep proposed edits separate from source data, and give each approved change a stable identifier so retries cannot apply it twice. Route item non-response through the approved imputation procedure and keep the original value or missing status, the revised value and the reason in the audit record. Earlier exploratory research on LLM-generated survey responses reinforces the value of checking subgroup relationships, response behaviour and established imputation baselines before drawing inferences from substituted values. [3, 6]

## Analysis, reporting and dissemination

**4. Reprocess an overlap period after a classifier change.** Anthropic’s December release starts a monthly publication cycle for measures drawn from Claude activity. It standardises classification across months and revises sampling, filtering and geography. Anthropic advises using the revised data as a fresh baseline. Offices using platform or administrative text can run old and new pipelines over the same period, compare category shares and publish a break note. Treat platform conversation shares as measurements of platform activity and document who and what the platform covers. [4]

**5. Make the official table easy to retrieve and cite.** Idescat launched its tools section on 18 December, bringing together a July Model Context Protocol (MCP) server, November experimental WebMCP support and a December plug-in that packages the server connection with instructions for AI assistants. An office can start with one public table and test questions that vary the reference period, boundary, units and language. Ask the assistant to show the table identifier and official link and check those against the returned cells. Include outdated editions, revisions and unavailable breakdowns in the test. [5]

## New in the AI tools tracker

These seven uses were newly verified for the tracker. Their evidence concerns earlier deployments or already documented public services, separate from the five developments above.

- **Chile.** The [2024 census autocoder]({{ '/ai-tools-tracker/' | relative_url }}#ine-chile-census-2024-coding) used Spanish-language neural models to code occupation and economic activity in the census. [11]
- **Indonesia.** Statistics Indonesia’s [AIDA in Halo PST]({{ '/ai-tools-tracker/' | relative_url }}#bps-jatim-aida) and [LATIFA]({{ '/ai-tools-tracker/' | relative_url }}#bps-jateng-latifa) help users find statistical information. The Sanggau district office documented its [KAWAN]({{ '/ai-tools-tracker/' | relative_url }}#bps-sanggau-kawan) WhatsApp deployment in 2024. [8–10]
- **Italy.** The [Istat.it chatbot]({{ '/ai-tools-tracker/' | relative_url }}#istat-website-chatbot) helps users search the institutional site. The [Contact Centre assistant]({{ '/ai-tools-tracker/' | relative_url }}#istat-contact-centre-assistant) helps users and survey respondents find guidance. The [IstatData assistant]({{ '/ai-tools-tracker/' | relative_url }}#istatdata-ai-assistant) helps users explore official tables. [12–13]

## Implementation and governance cautions

- Start with synthetic or public data. Before using identifiable survey or administrative records, approve the purpose, access, processing location, retention and deletion of prompts, documents and logs. Review the privacy risks across the full workflow and keep the audit record proportionate. [7]
- Agree in advance who can approve an edit or release. Record model, prompt, source and classification versions and preserve the ability to reproduce or reverse a batch.
- Evaluate results by language, reporting domain and code frequency. Check effects on weighted totals and uncertainty alongside time savings. Retain the current procedure for cases where the new method falls below the agreed thresholds.

## Implications for statistical offices

Pair each efficiency measure with an output-quality measure. In coding, track review minutes and changes to weighted totals by industry. In dissemination, track response time and the share of answers that reproduce the official value and cite the correct table. Assign the statistical owner responsibility for deciding when the evidence supports adoption.

## Next actions

1. Review the wording, universe and reference period of one AI-use question before the next collection wave.
2. Build a labelled coding sample with rare activities and set a referral threshold against the current procedure.
3. Rehearse an approved edit, a rejected edit and a retried batch on synthetic records.
4. Quantify the effect of a classifier change on one historical series using an overlap period.
5. Test bilingual requests for one public table, including an obsolete edition and an unavailable breakdown.

## Sources

1. Eurostat (15 and 17 December 2026), [AI use in EU enterprises](https://ec.europa.eu/eurostat/en/web/products-eurostat-news/w/ddn-20261215-2) and [generative AI use by individuals](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261217-3).
2. Google DeepMind (15 December 2026), [Gemini Decision 2 release](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/).
3. Mistral AI (17 December 2026), [Workflows general availability](https://docs.mistral.ai/resources/release-notes/workflows-ga).
4. Anthropic (15 December 2026), [Economic Index data release and methodology](https://www.anthropic.com/research/economic-index-data-release-december-2026).
5. Idescat (18 December 2026), [new AI-based tools section](https://www.idescat.cat/novetats/?id=5802&lang=en).
6. Leger et al. (6 December 2026), [audit of LLM-generated survey responses](https://arxiv.org/abs/2612.09959), exploratory preprint.
7. NIST (8 December 2026), [Privacy Framework 1.1](https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final), background guidance.
8. Statistics Indonesia, [AIDA in Halo PST](https://blitarkab.bps.go.id/id/news/2026/06/24/1398/halo-pst-edisi-24-juni-2026.html) (24 June 2026) and [generative AI in Halo PST and LATIFA](https://www.bps.go.id/id/news/2026/06/30/917/inovasi-ai-bps-raih-pengakuan-nasional-di-digital-innovation-awards-2026.html) (30 June 2026).
9. Statistics Indonesia, Sanggau Regency (23 July 2024), [KAWAN launch and language-processing features](https://sanggaukab.bps.go.id/id/news/2024/07/23/29/peresmian-chatbot-kawan-bps-sanggau--inovasi-digital-dalam-pelayanan-statistik.html).
10. Statistics Indonesia, Central Java, [LATIFA public service](https://latifa.jateng.pro/).
11. INE Chile, [2024 census operations report, post-census processing](https://censo2024.ine.gob.cl/wp-content/uploads/2025/05/MEMORIA-CENSO-2024.pdf#page=101).
12. Istat, [Istat.it chatbot launch](https://www.istat.it/notizia/e-online-il-nuovo-chatbot-di-istat-it/) (25 July 2025) and [AI project descriptions](https://www.istat.it/listituto/attivita/lintelligenza-artificiale-e-listat/progetti-realizzati-ai/).
13. Istat (December 2026), [Contact Centre use and conversation analysis](https://www.istat.it/storage/16-CNS/Poster-Area_5/14_5-roberta-roncati.pdf).
