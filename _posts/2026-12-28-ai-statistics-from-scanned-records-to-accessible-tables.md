---
layout: post
title: "AI for official statistics: from scanned records to accessible tables"
date: 2026-12-28
author: Dramane Bako
description: "Five developments on multilingual document processing, batch validation, model migration and accessible dissemination, plus fifteen documented uses for the AI tools tracker."
lang: en
translation_key: weekly-ai-update-2026-12-28
permalink: /2026/12/28/ai-statistics-from-scanned-records-to-accessible-tables/
categories: [AI, Survey Research, Weekly Update]
tags: [AI, surveys, official-statistics, administrative-data]
coverage_period: "21–27 December 2026"
source_count: "29 sources"
last_updated: 2026-12-28
toc: true
---

## Executive summary

A multilingual model release and a new PDF accessibility benchmark address different problems at either end of the statistical production chain: reading source records accurately and making published tables usable. Databricks made its asynchronous AI functions API generally available, Anthropic’s model upgrade exposed changes that can break existing code, and Lyzr added options for repeating evaluations of AI assistants. The common test for a statistical office is whether a figure can still be traced to its source, checked against the applicable rules and read correctly by its intended audience.

## At a glance

| Development | Lifecycle stage | Maturity | Practical test |
|---|---|---|---|
| Villanova2 technical report, 21 December [1] | Collect, integrate and process | Emerging. Open models and an author-run benchmark | Check extraction by language, form layout and field |
| Databricks asynchronous AI functions API, 22 December [2] | Process and validate | Stable vendor API. In-platform AI Function tasks remain in beta | Reconcile every output row with the input manifest |
| Claude 5.6 API releases, 21–22 December [3] | Build, process and govern | Released models. Resumable Messages is in beta | Test schema failures, resumptions and data retention |
| Lyzr Agent Studio 2.2, 22 December [4] | Evaluate and disseminate | Released vendor functionality | Test answers against official table cells and metadata |
| PDF accessibility benchmark, 22 December [5] | Disseminate | Emerging. Preprint | Check table headers, reading order and footnotes with a screen reader |

Here, “stable” refers to a provider’s general-availability status. Preview features can change, and emerging evidence comes from research or benchmarks that need local replication.

## Collection and integration

**1. Test multilingual extraction on the documents you actually receive.** Simonazzi and colleagues released the Villanova2 report on 21 December. It describes open models for English, French, German, Italian and Spanish, including vision-language variants tested on the authors’ document-understanding benchmark. For a household expenditure survey or a project integrating scanned administrative returns, compare extraction with the existing optical character recognition workflow on an approved set of pages. Score dates, decimal separators, table headers and codes separately. Keep the document and page reference for each extracted value and route unreadable fields to an editor. The published benchmark does not establish accuracy on handwritten returns, bilingual forms or other languages. [1]

## Processing, editing and validation

**2. Reconcile batch results before they enter the production dataset.** Databricks moved its asynchronous API for AI functions to general availability on 22 December with support for `ai_decide`. Its in-platform tasks for document parsing, extraction and classification remain in beta. On an approved administrative extract, use a small batch to test how suggested classifications or validation flags return to the source records. Preserve input identifiers and compare counts, rejects and duplicate identifiers after a retry. Apply deterministic range and consistency rules first. Review the effect of any proposed correction on survey-weighted totals by domain. [2]

**3. Rehearse model upgrades and interruptions.** Anthropic released Claude Opus 5.6 and Sonnet 5.6 on 21 December. Its release notes document migration differences, including a new failure reason for some structured responses or strict tool calls. Resumable Messages, introduced in beta on 22 December, uses a resumption token to continue certain stopped responses. Statistical teams using coding assistants to maintain production scripts can replay a frozen test suite across old and new model versions, check that schema failures reach the review queue and verify that resuming a request cannot apply an edit twice. The direct Claude API release notes specify 30-day retention for Opus 5.6 unless the organisation is eligible for zero data retention. Verify the terms for the actual deployment route before using protected material. [3]

## Evaluation, reporting and dissemination

**4. Score a statistical assistant against official figures and metadata.** Lyzr’s 22 December Agent Studio update allows teams to reuse evaluation datasets and compare scores across runs. Its changelog documents several ways to build cases, including hand-written cases and CSV or JSONL uploads. A dissemination team can build its evaluation set from published tables, with expected table identifiers, figures, reference periods, geographies and units. Include prompts that request suppressed cells or breakdowns that the office does not publish. Use exact comparisons for numbers and identifiers, with review by a statistician for explanations and appropriate refusals. [4]

**5. Check statistical PDF tables with people and assistive technology.** In a 22 December preprint, Benjamin C. Liu compared a geometry-based PDF tagging tool with existing parsers and vision-language models. The benchmark covered text, reading order, headings, lists and tables. In the external set of 50 real documents, the proposed method trailed the leading parsers, mainly because of table errors. For a census or survey bulletin, test a multi-level header, a continuation page and the association between figures and footnotes in a screen reader. Publish an accessible HTML table or data download alongside the PDF. [5]

## New in the AI tools tracker

The tracker records fifteen newly verified uses. This week’s notice for Kazakhstan’s AI Stat confirms that an existing service is an official contact route. The service launched in May.

- **European Union and United Kingdom.** Eurostat’s [Web Intelligence Hub online job advertisement classifier]({{ '/ai-tools-tracker/' | relative_url }}#eurostat-wih-online-job-advertisements) supports published statistics under development on demand for ICT specialists. The ONS documented [ClassifAI]({{ '/ai-tools-tracker/' | relative_url }}#ons-classifai) in production for occupation and industry coding in two economic surveys in 2025. [6–7]
- **Hong Kong, China.** The Census and Statistics Department deployed its [2026 census autocoder]({{ '/ai-tools-tracker/' | relative_url }}#hk-census-2026-autocoding) with human review for higher-risk cases. Its [trade declaration validation models]({{ '/ai-tools-tracker/' | relative_url }}#hk-trade-declaration-validation), fully implemented by early 2024, verify commodity codes and flag unusual declared unit values. [8–9]
- **Singapore.** The Department of Statistics used [machine learning to code occupations and industries in Census 2020]({{ '/ai-tools-tracker/' | relative_url }}#singstat-census-2020-autocoding). It used [AI-enhanced receipt processing and machine learning for expenditure coding in its 2023 household survey]({{ '/ai-tools-tracker/' | relative_url }}#singstat-hes-2023-receipt-processing). [10–11]
- **Republic of Korea.** The 2025 Population and Housing Census used [automated occupation coding]({{ '/ai-tools-tracker/' | relative_url }}#korea-census-2025-occupation-autocoding) in production and an [AI-assisted contact centre]({{ '/ai-tools-tracker/' | relative_url }}#korea-census-2025-ai-contact-centre) to answer first-line questions. [12–13]

- **Kazakhstan.** The bureau uses [AI to classify fiscal receipts for the consumer price index]({{ '/ai-tools-tracker/' | relative_url }}#kazakhstan-cpi-receipt-classification). A 24 December notice directs users to the existing [AI Stat assistant]({{ '/ai-tools-tracker/' | relative_url }}#kazakhstan-ai-stat). [Sanaq Myrza]({{ '/ai-tools-tracker/' | relative_url }}#kazakhstan-sanaq-myrza) supported respondents during the 2025 Agricultural Census. [14–16]
- **New Zealand.** Stats NZ uses [machine learning to estimate provisional international migration]({{ '/ai-tools-tracker/' | relative_url }}#stats-nz-migration-status-model), [to match and group products for consumer price statistics]({{ '/ai-tools-tracker/' | relative_url }}#stats-nz-consumer-price-product-matching) and [to estimate usual residence from administrative addresses]({{ '/ai-tools-tracker/' | relative_url }}#stats-nz-usual-residence-address). This last model was used for the 2023 Census and retrained for Population measures 2025. [17–18]
- **United States.** The Census Bureau’s [American Community Survey autocoder]({{ '/ai-tools-tracker/' | relative_url }}#us-census-acs-llm-autocoder) assigns industry and occupation codes and routes cases below the acceptance thresholds to clerical coders. The working paper documents routine monthly operations. [19]

## Implementation and governance cautions

- Use public or synthetic records for initial tests. For confidential inputs, approve the processing location, retention, access, deletion and logging arrangements by deployment route. Keep raw confidential fields out of shared evaluation logs.
- Preserve the original value or missing status, the proposed replacement, its source and the decision made by the reviewer. Refer unreadable values for review. Where imputation is required, apply the approved statistical procedure and retain the imputation flag.
- Measure extraction and coding errors by language, code frequency and reporting domain. Before promoting a model, verify its effect on weighted estimates and rare categories. Keep a reproducible baseline and a way to roll back.
- Keep publication and disclosure decisions under the statistical office’s control. Test that assistants respect suppression and access constraints even when several tables could be combined.

## Implications for statistical offices

Put verification effort where errors can propagate into published figures. Source-page references let editors resolve an ambiguous value. Stable record identifiers let processing teams reconcile batches. Table identifiers, units and footnotes let readers audit a published answer. These controls can be shared across teams even when they use different tools.

## Next actions

1. Assemble a labelled set of multilingual forms or receipts, including poor scans, and set acceptance criteria for critical fields.
2. Run a batch with a deliberate interruption and reconcile the outputs against the original input identifiers.
3. Replay one coding or validation pipeline after a model version change and quantify any changes to weighted totals.
4. Create a test set from one official table, covering metadata, revisions and suppression.
5. Check one PDF bulletin with a screen reader and publish a usable table or data download alongside it.

## Sources

1. Simonazzi et al. (21 December 2026), [Villanova2 technical report](https://arxiv.org/abs/2612.35911), preprint and author benchmark.
2. Databricks (22 December 2026 entry), [December product release notes](https://docs.databricks.com/aws/en/release-notes/product/2026/december).
3. Anthropic (21 and 22 December 2026 entries), [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview).
4. Lyzr (22 December 2026), [Agent Studio 2.2 changelog](https://docs.lyzr.ai/enterprise/agent-studio/changelog).
5. Liu (22 December 2026), [PDF accessibility benchmark](https://arxiv.org/abs/2612.38002), preprint.
6. Eurostat, [metadata for demand for ICT specialists in online job advertisements](https://ec.europa.eu/eurostat/cache/metadata/en/isoc_sk_oja_esmsip2.htm) and [Web Intelligence Hub overview](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/wdn-20260326-1) (26 March 2026).
7. ONS (December 2025), [economic statistics progress update](https://cy.ons.gov.uk/aboutus/ourstrategyandplans/onsimprovementplans/onseconomicstatistics/onsplanforeconomicstatisticsprogressupdatedecember2025).
8. C&SD (9 March 2026), [2026 census autocoding presentation](https://www.unescap.org/sites/default/d8files/event-documents/HK_Coding_classification_with_AI_StatsCafe_9Mar2026.pdf) and ESCAP’s [account of the operational deployment](https://www.unescap.org/events/2026/asia-pacific-stats-cafe-series-coding-classification-ai).
9. C&SD, [trade declaration validation, English](https://www.censtatd.gov.hk/en/dsc_2025b.html) and [Chinese](https://www.censtatd.gov.hk/tc/dsc_2025b.html).
10. Singapore Department of Statistics, [AI and Generative AI Playbook](https://assets.app.optical.gov.sg/singstat/production/published/assets/77c417e8-d82e-49b3-9e31-754fced4a38f.pdf#page=13), and DOS authors, [Census 2020 and the development of DICE](https://knowledge.csc.gov.sg/ethos-issue-27/supercharging-statistics-with-ai/).
11. Singapore Department of Statistics, [Report on the Household Expenditure Survey 2023, data processing](https://www.singstat.gov.sg/files/a8aac6d0-0250-4804-bfb0-3712695cdf24.pdf#page=97).
12. Statistics Korea (December 2024), [official statement on the AI classification system](https://www.unescap.org/sites/default/d8files/event-documents/Agenda3-Rep_Korea_CST9_11-13Dec2024.pdf#page=1), and ESCAP (2026), [confirmation of use in the 2025 census](https://unstats.un.org/capacity-development/events/2026/asia-pacific-workshop/presentations/1_ESCAP_pilots_2_production.pdf#page=14).
13. Ministry of Data and Statistics, Republic of Korea, [opening of the census contact centre](https://www.mods.go.kr/board.es?act=view&bid=203&list_no=438847&mid=a10301020200) (16 October 2025) and [retrospective account of contact-centre operations](https://mods.go.kr/boardDownload.es?bid=11887&list_no=444209&seq=1#page=16) (both in Korean).
14. Bureau of National Statistics, Kazakhstan (6 November 2026), [use of AI-classified fiscal receipts in the CPI](https://stat.gov.kz/ru/news/god-tsifrovizatsii-i-ii-kak-novye-tekhnologii-menyayut-statistiku-kazakhstana/) (Russian).
15. Bureau of National Statistics, Kazakhstan, [launch of AI Stat after the pilot](https://stat.gov.kz/ru/news/kazakhstan-zapustil-ai-pomoshchnika-dlya-raboty-so-statistikoy/) (4 May 2026) and [public contact notice](https://stat.gov.kz/ru/ads/524680/) (24 December 2026) (both in Russian).
16. Kazakhstan’s [2025 Agricultural Census presentation](https://www.fao.org/media/docs/statisticslibraries/wca/chengdu--2025/d1s2-7_kazakhstan-presentation.pdf?Status=Master#page=9) hosted by FAO, and the bureau’s [retrospective account of the census assistant](https://stat.gov.kz/news/aza-stan-statistikaly-derekterdi-ashy-ty-y-boyynsha-lemni-zdik-ondy-yna-endi/) (Kazakh).
17. Stats NZ, [AI transparency register](https://www.stats.govt.nz/assets/Uploads/Corporate/AI-transparency-register/Stats-NZ-Artificial-Intelligence-AI-transparency-register.xlsx) (updated 25 November 2026, spreadsheet) and [model for provisional migration estimates](https://datainfoplus.stats.govt.nz/item/nz.govt.stats/5e88544a-a7ab-423d-8928-33ae5d346d7a/4).
18. Stats NZ, [2023 Census usual residence methodology](https://www.stats.govt.nz/assets/Methods/Predicting-usual-residence-address-from-admin-data-in-the-2023-Census/Predicting-usual-residence-address-from-admin-data-in-the-2023-census.pdf#page=8) and [Population measures 2025 methodology](https://www.stats.govt.nz/assets/Methods/Methodology-for-admin-data-based-statistics-Population-measures-2025/methodology-for-admin-data-based-statistics-population-measures-2025.pdf#page=27).
19. US Census Bureau (7 December 2026), [American Community Survey autocoder methods and production monitoring](https://www2.census.gov/library/working-papers/2026/demo/sehsd-wp2026-23.pdf#page=15).
