---
layout: post
title: "When machines become the audience: who controls the interpretation of official statistics?"
date: 2026-12-30
author: Dramane Bako
description: "How statistical offices can preserve the meaning of official figures when AI assistants become intermediaries between producers and society."
lang: en
translation_key: perspectives-machines-audience-2026-12-30
permalink: /2026/12/30/when-machines-become-the-audience/
rubric: perspectives
categories: [AI, Perspectives, Official Statistics]
tags: [AI, official-statistics, dissemination, metadata, public-trust]
---

Imagine a policymaker asking an AI assistant whether agricultural employment is declining. Within seconds, the assistant produces a figure and a convincing explanation. The policymaker never opens the statistical office's website.

The number may be correct, yet the conclusion may be wrong. A declining share of agricultural employment does not necessarily mean fewer people work in agriculture: total employment may have grown faster. A figure for the latest available year may also be mistaken for an estimate of current conditions.

This hypothetical example illustrates a new challenge. **What happens when statistical institutions produce reliable information, but machines increasingly determine how people encounter and interpret it?**

## From publishing statistics to serving intelligent intermediaries

Statistical offices have long relied on intermediaries, including journalists, researchers and data platforms. AI assistants differ in that they can retrieve information, combine sources, calculate derived indicators and generate a personalised explanation in a single interaction. They can also answer from outdated information or produce unsupported claims.

The shift is already visible. Cloudflare reported that automated systems accounted for 60% of requests for HTML content on its network during 2026 [3]. This includes search crawlers, training crawlers and other bots, not just assistants answering users. It is neither a measure of unique people nor an estimate of traffic to statistical websites.

More directly relevant, the October 2026 conference of the Directors General of National Statistical Institutes (DGINS) in Bern identified AI search engines as increasingly important gateways to European official statistics [2]. The OECD's updated quality framework, published in November 2026, also addresses the preservation of meaning and provenance when AI mediates access to data [5].

These developments establish an institutional concern, not proof that most citizens already obtain their statistics through AI.

## A considerable opportunity for public access

An assistant could help a farmer, journalist or local government officer find relevant statistics without learning a complex database interface. It could explain the difference between a census and a sample survey, translate statistical terminology, or guide a user towards the appropriate geographical breakdown.

This could make statistical information more accessible to people who lack specialist training or who work in languages poorly served by existing publications. It might also reduce repetitive requests to statistical help desks.

The Statistical Institute of Catalonia (Idescat) offers a concrete example. In December 2026 it brought together services that connect compatible assistants to its published statistics, including a Model Context Protocol (MCP) server, which is a standardised way for an assistant to query external tools and data [6, 7]. Its service can return links to original tables and perform common calculations on the server. These are documented capabilities, not independent evidence that every resulting answer is correct.

The opportunity is to make the official source easier to use, not to make an AI assistant the sole gateway to it.

## When correct numbers lead to incorrect conclusions

A statistical figure is inseparable from its definition, population, unit, reference period and limitations. Consider a fictional agricultural census reporting that 40% of holdings have access to irrigation, while 15% of agricultural land is irrigated. Both figures can be true. An assistant that reports that 40% of agricultural land is irrigated has confused two different denominators.

Other errors can arise when a provisional estimate is presented as final, a suppressed cell is treated as zero, a change in geographical boundaries is ignored, or a difference between two survey estimates is described as statistically significant without considering uncertainty.

There is evidence of related problems outside official statistics. A 2025 EBU/BBC evaluation of more than 3,000 AI answers about news and current affairs, involving public service media across 18 countries, found significant issues in 45% of answers [4]. This is not an error rate for statistical queries, and the tested systems may have changed since then. It nevertheless illustrates why an authoritative source does not automatically guarantee a faithful answer.

There is also a societal risk: an assistant may favour statistics that are easier to retrieve, more widely cited or available in dominant languages. Smaller statistical systems could become less visible even when their data are relevant. The scale of this potential imbalance remains to be measured.

## Who is responsible for interpretation?

The UN Fundamental Principles of Official Statistics provide a useful starting point. Principle 3 concerns the information needed for correct interpretation; Principle 4 recognises the right of statistical agencies to respond to misuse and erroneous interpretation [1].

These principles do not give statistical institutions exclusive authority over public debate. Citizens must remain free to question methods, combine evidence and draw their own conclusions.

Responsibility should instead be shared. Statistical producers should make definitions, limitations and revisions easy to retrieve. AI providers should distinguish official observations from their own calculations or commentary, link to supporting evidence and acknowledge when information is unavailable. Users should be able to verify consequential claims independently.

A statistical office cannot guarantee every external answer, but it can identify recurring problems, improve its dissemination infrastructure and publicly correct significant misinterpretations.

## A framework for preserving statistical meaning

The following five dimensions are proposed as a practical evaluation framework, building on the DGINS conclusions and OECD quality framework [2, 5]. They are not a new international standard.

| Dimension | Question to ask | Example of failure |
| --- | --- | --- |
| Numerical fidelity | Does the value and unit match the source, allowing justified rounding? | Tonnes reported as kilograms |
| Semantic fidelity | Are the indicator, denominator and population correct? | Holdings confused with hectares |
| Temporal fidelity | Are the reference period and revision status correct? | A superseded estimate presented as current |
| Contextual fidelity | Are material limitations, coverage and uncertainty retained? | A sample estimate treated as an exact count |
| Source fidelity | Does the cited official table actually support the claim? | A valid link to an unrelated dataset |

An office could test 50 questions about a public dataset, using reference answers reviewed by statisticians. Include different languages, ambiguous wording, revisions, unavailable breakdowns and questions requiring calculations. For each applicable dimension, record pass or fail against predefined criteria; record non-applicable dimensions separately.

Report the proportion of answers passing each dimension and the proportion passing all applicable dimensions. Keep unanswered questions in the evaluation: appropriate abstention should be distinguished from an unsupported answer or an unnecessary refusal. A serious error should not be hidden by averaging it with other successful checks.

Repeat the exercise across assistants, dates and model versions. Such a benchmark measures performance on the chosen questions, not the accuracy of all answers received by the public.

## What statistical offices can do now

- **Attach context to data.** Publish definitions, units, denominators, geographical codes, reference periods, revision dates and relevant uncertainty alongside values in machine-readable formats. SDMX provides an established foundation for exchanging structured statistical data and metadata [8].
- **Provide authoritative retrieval routes.** Use stable table identifiers, accessible web pages and documented application programming interfaces (APIs). Where appropriate, experiment with assistant-compatible services without making public access dependent on a particular vendor.
- **Test external interpretation.** Start with a small set of high-demand indicators, assess the five dimensions above and repeat after major model or dataset changes. Use only public information in external tests.
- **Create a correction channel.** Allow users to report misleading AI answers, publish clarifications and engage with providers when systematic problems are identified.
- **Measure reach beyond downloads.** Combine conventional web analytics with user surveys, citation audits and available aggregate referral information. Automated requests are not equivalent to people reached; indirect use will remain partly unobservable.

Resource-constrained offices need not build their own language models. Improving the metadata for a few priority indicators and sharing multilingual evaluation questions across institutions can be a sensible first step. Maintain accessible human-facing services, confidentiality safeguards and reasonable protections against excessive automated traffic.

## Conclusion — Publishing is no longer enough

The previous Perspectives articles asked whether machines could act on behalf of statistical institutions and speak on behalf of survey respondents. The next question is whether machines can faithfully explain official evidence to society.

The objective is not to control every interpretation or discourage independent analysis. It is to ensure that users can distinguish official evidence from machine-generated explanation, and can trace important claims back to their sources.

**A statistic has not fully served its public purpose merely because it has been published. Its meaning must also survive the journey to the user.**

## References

1. [United Nations (2014). Fundamental Principles of Official Statistics](https://unstats.un.org/fpos/).
2. [DGINS (2026). AI-readiness and Responsible Redistribution of European Data and Official Statistics: Final Conclusions](https://ec.europa.eu/eurostat/documents/d/european-statistical-system/dgins-2026-draft-conclusions-final-clean).
3. [Cloudflare (2026). A year in milliseconds: 2026 Radar Year in Review](https://blog.cloudflare.com/radar-2026-year-in-review/).
4. [EBU and BBC (2025). News Integrity in AI Assistants](https://www.ebu.ch/research/open/report/news-integrity-in-ai-assistants).
5. [OECD (2026). OECD Statistics and Data Quality Assurance Framework](https://doi.org/10.1787/1d7d2416-en).
6. [Idescat (2026). New section on AI-based tools](https://www.idescat.cat/novetats/?id=5802&lang=en).
7. [Idescat. AI-based tools: technical and user guidance](https://www.idescat.cat/serveis/ia/?lang=en).
8. [UNSD. Statistical Data and Metadata Exchange (SDMX)](https://unstats.un.org/unsd/methodology/sdmx/).

*Related reading:* [AI-ready dissemination and governed automation]({{ '/ai-ready-dissemination-governed-automation/' | relative_url }}) and [AI for official statistics: from classification to data discovery]({{ '/2026/12/21/ai-statistics-from-classification-to-discovery/' | relative_url }}).
