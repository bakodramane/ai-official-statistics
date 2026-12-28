---
layout: post
title: "AI for official statistics: from scanned records to accessible tables"
date: 2026-12-28
author: Dramane Bako
description: "Five developments on reading scanned records, checking AI tools and publishing accessible tables, plus fifteen documented uses for the AI tools tracker."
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

## This week in brief

A blurred receipt, a missing result in a batch of records or a table that a screen reader reads in the wrong order can all create problems for a statistical office. This week’s developments offer ways to tackle each of these issues. They also show where familiar quality checks still matter. Can you trace a value back to the original page? Would changing the AI model affect your estimates? Can readers make sense of the published table?

## At a glance

| Development | Where it fits | What is available | What to check |
|---|---|---|---|
| Villanova2 technical report, 21 December [1] | Reading scanned forms and receipts | Open models, tested by the authors | Which fields are read correctly for each language and form layout? |
| Databricks batch processing update, 22 December [2] | Processing and checking records | The programming interface is generally available. Built-in document and classification tasks are still in testing | Does every result match an original record? |
| Claude 5.6 releases, 21–22 December [3] | Updating tools used in production | Two models released. The option to resume interrupted responses is still in testing | What happens when a response fails a check or is interrupted? How long are data kept? |
| Lyzr Agent Studio 2.2, 22 December [4] | Testing assistants that answer questions about statistics | The provider added ways to repeat and compare tests | Do answers match the published figures, periods and units? |
| PDF accessibility study, 22 December [5] | Publishing usable tables | Early research shared as a preprint | Does a screen reader link each figure to the right headings and notes? |

Availability describes what the provider has released. Try the tool on examples from your own statistical work before relying on it in production.

## Collection and integration

**1. See how well AI reads the forms you receive.** A model that can read both images and text may help turn scanned forms or receipts into data. On 21 December, Simonazzi and colleagues released the Villanova2 report on open models covering English, French, German, Italian and Spanish. If your office is testing one of these tools, try a small, approved sample of the documents you handle, such as receipts from a household expenditure survey. Compare results with your current text-recognition process. Check dates, decimal separators, table headings and codes separately. Keep the page reference and send unclear entries to a reviewer. Handwritten forms, bilingual forms and other languages need their own tests. [1]

## Processing, editing and validation

**2. Check that every result matches an input record.** On 22 December, Databricks made its AI batch processing interface generally available. A batch lets you submit a group of records and collect the results later. Built-in tools for reading documents, extracting fields and assigning codes are still in testing. If you try batch processing on approved administrative records, keep the original identifiers so you can match suggested codes and flagged values to the right records. After a retry, look for missing, rejected or duplicate results. Run your usual range and consistency checks first. Then see whether the suggested corrections change weighted totals for any group you report on. [2]

**3. Run the same tests before and after a model update.** Anthropic released Claude Opus 5.6 and Sonnet 5.6 on 21 December. The new versions can report some failures differently when software expects a response in a set format. From 22 December, a trial feature also lets software resume certain interrupted responses. If your team uses a coding assistant to maintain statistical programs, run the same tests on both model versions. Check that failures reach the right reviewer and that resuming a request cannot apply the same edit twice. The release notes for the direct Claude programming interface say Opus 5.6 data are kept for 30 days unless the organisation qualifies for zero data retention. Check the rules that apply to your setup before using confidential material. [3]

## Evaluation, reporting and dissemination

**4. Check an assistant’s answers against a table you already publish.** Lyzr’s 22 December update lets teams reuse a set of test questions and compare results across runs. You can enter questions by hand or import them from a file, such as a CSV. Start with one published table. Ask a few questions about it and write down the expected figure, table identifier, period, geographic area and unit. Also ask for figures your office withholds for confidentiality or breakdowns it does not publish. You can compare figures and identifiers automatically. Ask a statistician to review the explanations and check that the assistant handles restricted requests appropriately. [4]

**5. Listen to a published table with a screen reader.** In a preprint released on 22 December, Benjamin C. Liu compared a tool that uses the position of text on a PDF page to identify headings, lists and tables with other document-reading tools. The comparison covered reading order as well as how the tools handled each element. On a set of 50 real documents, the proposed method performed less well than the leading tools, mainly because it made errors in tables. Try a census or survey bulletin with multi-level headings, a table that continues onto another page and footnotes that qualify individual figures. Check how a screen reader reads each of them. An accessible web table or downloadable data file alongside the PDF gives readers another way to use the figures. [5]

## New in the AI tools tracker

We’ve added fifteen documented examples of how statistical offices use AI in their work. A notice in Kazakhstan this week also confirmed that AI Stat, which launched in May, is an official way to contact the bureau.

- **European Union and United Kingdom.** Eurostat’s [Web Intelligence Hub online job advertisement classifier]({{ '/ai-tools-tracker/' | relative_url }}#eurostat-wih-online-job-advertisements) supports published statistics under development on demand for ICT specialists. The ONS documented [ClassifAI]({{ '/ai-tools-tracker/' | relative_url }}#ons-classifai) in production for occupation and industry coding in two economic surveys in 2025. [6–7]
- **Hong Kong, China.** The Census and Statistics Department deployed its [2026 census autocoder]({{ '/ai-tools-tracker/' | relative_url }}#hk-census-2026-autocoding) with human review for higher-risk cases. Its [trade declaration validation models]({{ '/ai-tools-tracker/' | relative_url }}#hk-trade-declaration-validation), fully implemented by early 2024, verify commodity codes and flag unusual declared unit values. [8–9]
- **Singapore.** The Department of Statistics used [machine learning to code occupations and industries in Census 2020]({{ '/ai-tools-tracker/' | relative_url }}#singstat-census-2020-autocoding). It used [AI-enhanced receipt processing and machine learning for expenditure coding in its 2023 household survey]({{ '/ai-tools-tracker/' | relative_url }}#singstat-hes-2023-receipt-processing). [10–11]
- **Republic of Korea.** The 2025 Population and Housing Census used [automated occupation coding]({{ '/ai-tools-tracker/' | relative_url }}#korea-census-2025-occupation-autocoding) in production and an [AI-assisted contact centre]({{ '/ai-tools-tracker/' | relative_url }}#korea-census-2025-ai-contact-centre) to answer respondents’ initial questions. [12–13]
- **Kazakhstan.** The bureau uses [AI to classify fiscal receipts for the consumer price index]({{ '/ai-tools-tracker/' | relative_url }}#kazakhstan-cpi-receipt-classification). A 24 December notice directs users to the existing [AI Stat assistant]({{ '/ai-tools-tracker/' | relative_url }}#kazakhstan-ai-stat). [Sanaq Myrza]({{ '/ai-tools-tracker/' | relative_url }}#kazakhstan-sanaq-myrza) supported respondents during the 2025 Agricultural Census. [14–16]
- **New Zealand.** Stats NZ uses [machine learning to estimate provisional international migration]({{ '/ai-tools-tracker/' | relative_url }}#stats-nz-migration-status-model), [to match and group products for consumer price statistics]({{ '/ai-tools-tracker/' | relative_url }}#stats-nz-consumer-price-product-matching) and [to estimate usual residence from administrative addresses]({{ '/ai-tools-tracker/' | relative_url }}#stats-nz-usual-residence-address). This last model was used for the 2023 Census and retrained for Population measures 2025. [17–18]
- **United States.** The Census Bureau’s [American Community Survey autocoder]({{ '/ai-tools-tracker/' | relative_url }}#us-census-acs-llm-autocoder) assigns industry and occupation codes and sends cases where the suggested code falls below the acceptance threshold to staff for review. The working paper describes how the system is used each month. [19]

## Protecting data and checking quality

- Start with public or simulated records. Before using confidential records, agree where the tool will process them, who can access them, how long they will be kept, when they will be deleted and what the system will log. Keep confidential values out of shared test logs.
- Keep the original value or missing-data status alongside the suggested value, its source and the reviewer’s decision. Send unclear values for review. Where imputation is needed, use the office’s approved method and flag the imputed values.
- Measure reading and coding errors by language, code frequency and reporting group. Before using a new model in production, compare weighted estimates and results for rare categories. Keep a reproducible record of how the previous method performed and a way to return to it.
- Keep publication and confidentiality decisions with the statistical office. Check that an assistant respects access limits and does not reveal suppressed figures, including when a user combines answers from several tables.

## Recommendations for statistical offices

If your office wants to try one of these ideas, start with a task your team already knows how to check. The right starting point depends on where errors or delays occur in your work.

1. **For teams working with scanned records**, compare a small sample of forms or receipts with values checked by staff. Include several languages and some poor-quality scans. Agree beforehand how accurate the tool needs to be on the fields that matter most.
2. **For data-processing teams**, interrupt a small test batch, then restart it. Use the original record identifiers to see whether any results are missing or duplicated.
3. **For teams maintaining coding or validation tools**, run the same records through the old and new model versions. Compare weighted totals and investigate any changes before switching.
4. **For teams testing an AI assistant**, start with one official table. Ask questions that check whether the assistant uses the right units, picks up revised figures and respects confidentiality rules.
5. **For publication teams**, listen to one PDF bulletin with a screen reader. Check whether each figure is read with the right heading and note, then provide an accessible web table or data download alongside the bulletin.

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
