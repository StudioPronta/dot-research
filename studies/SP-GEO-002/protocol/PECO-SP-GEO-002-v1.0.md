# PECO statement — SP-GEO-002 v1.0
Study: How people ask a web-connected AI to find a local business
Owner: Studio Pronta Lab · Locked: 15 December 2026 (SHA-256 in PLAN.sha256) · Licence: CC BY-SA 4.0
Master language: English. Other language versions are written natively and are not authoritative.

## What PECO is
PECO frames a research question before any data is collected, so that every later choice (corpus, filter, coding, statistics) can be checked against it. It is the observational form of PICO, the standard question framework of evidence-based medicine. In PECO the "I" (intervention) becomes "E" (exposure), because an observational study changes nothing for anyone; it only records what already happens. Reference: Morgan RL, Whaley P, Thayer KA, Schünemann HJ. Identifying the PECO: a framework for formulating good questions to explore the association of environmental and other exposures with health outcomes. Environment International 2018;121:1027-1031.

SP-GEO rule: every Studio Pronta study opens with a locked PECO. No data is extracted, bought or coded before the PECO is hashed.

## The four letters

**P — Population.** Who or what is studied.
People who ask a web-connected AI assistant to find a local business in three sectors: food service (restaurants, cafés, bars), health (doctors, dentists, pharmacies, clinics) and food retail (grocery, butcher, market). Period: 2025-2026. Languages: English, French, German, Spanish, Bulgarian, Chinese.
Sector choice rests on dated surveys: Yext 2026 (food service first, 52 %), SOCi 2026 (health 21 % and grocery 19 % of AI-first journeys).

**E — Exposure.** The characteristic whose variation is observed.
How the request is worded: (a) a short keyword-style query ("best restaurant Sofia"), or (b) a conversational request carrying conditions (price, distance, opening hours, accessibility, language spoken, group or child, reviews, other).

**C — Comparison.** What the exposure is compared across.
C1 languages · C2 sectors · C3 period: 2023-2024 corpora without web search (WildChat-1M, LMSYS-Chat-1M) against 2025 corpus with web search (Search Arena 24k).

**O — Outcomes.** What is measured, defined before data.
O1 share of keyword-style vs conversational requests · O2 frequency of each condition type · O3 share of local-business requests among all conversations · each with a 95 % confidence interval.

## Research question
When people ask a web-connected AI to find a local business, how do they word the request, which conditions do they state, and does this differ by language, sector and period?

## Known limits at lock time
C1 cannot be answered from Search Arena alone (0 Bulgarian candidates, 5 French): a native-language panel is required. Search Arena users skew towards advanced users. Studio Pronta sells GEO services: conflict of interest declared.
