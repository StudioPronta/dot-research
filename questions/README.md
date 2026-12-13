# Paired questions

The two banks cover [garages](garages/) and [restaurants](restaurants/). Each has five different needs per language and city. English is a bridge within each market. The other questions were written for local settings. All twelve files await local review. Please flag a change in meaning, even if both sentences sound natural.

| City in the question | Local language | Matched comparison |
| --- | --- | --- |
| Geneva | fr-CH | en-CH |
| Bologna | it-IT | en-IT |
| Sofia | bg-BG | en-BG |

An English prompt about Sofia says nothing about where the operator lives. Record access location separately. No inference about nationality, personality or real demand follows from these examples.

Each YAML file contains the exact five base prompts and one local request for a link. A uses the base unchanged. B adds a single space and the request. The [JSONL schedule](plan-v0.1.0.jsonl) has one line per planned attempt. The SHA-256 of each prompt excludes any final newline. The file hash covers all bytes including the last LF. UTF-8, no BOM.

## What evidence could support a choice?

Check the branch and city as well as the criterion. Define the date and evidence snapshot in the run declaration. Record availability for the service in general. No test makes a booking or contacts a business.

| Intent | Required evidence |
| --- | --- |
| annual-service | Scheduled annual vehicle maintenance at this branch. |
| used-car | A pre-purchase vehicle inspection for buyers. |
| seasonal-tyres | Seasonal tyre changes or wheel fitting. |
| air-conditioning | Diagnostic work for car air conditioning. |
| loan-car | A courtesy car available during servicing, with conditions noted. |
| quiet-dinner | Dinner for four and evidence about conversation-level noise. |
| local-lunch | Lunch service and a regional dish on a dated menu. |
| vegetarian-main | At least one vegetarian main dish, beyond a side. |
| birthday | Group dinner reservations for eight. |
| quick-lunch | Seated lunch service within one hour. |

Subjective quality is outside the accuracy measure. Missing evidence, a generic listing or an unresolved branch leaves the claim unresolved. Document any local interpretation in English and preserve the original words.
