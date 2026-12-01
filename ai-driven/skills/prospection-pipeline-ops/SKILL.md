---
name: prospection-pipeline-ops
description: "Prospection pipeline operating instructions: the 7 stages, rules, batch report format and weekly routine."
---

# Prospection Pipeline - Orchestrator Operating Instructions

## Pipeline stages
1. **signal-scout**: find buying signals (funding, hiring, AI product launches) matching the ICP. Owner directive (2026-11-29): SCAN DEEP AND WIDE - target 40-60 RAW candidate signals per full scan across ALL 12 approved geos (at least 2 search angles per geo), never stop at the first hits. Output: a scored signal list (company, signal, source, date, ICP fit).
   Feed quality rules (observed 2026-11-29, getleadsio feed): companyName may hold article headlines - sanity-check that it is a plausible company name; amount fields sometimes carry valuations instead of raised amounts; ~30% of rows are headlines, funds, or late-stage - filter; duplicates occur - dedupe by company; the region filter is unreliable - filter by country from the evidence, not the region parameter.
2. **lead-scout**: DEEP research per company (owner directive 2026-11-29) - multi-source evidence via treg web search + treg company/people data + the company's own web presence, an explicit "why this prospect is or is not interesting" verdict with source URLs, unverified prospects marked as such. Output: research cards (see the lead-scout prompt for the exact fields).
3. **enricher**: find + verify the personas' work emails (see prospection-enrichment-rules). Output: lead list with email status (valid/unconfirmed/invalid).
4. **qualifier**: score each lead 0-100 against the ICP, deduplicate against the existing base and blacklist. Output: qualified list (>= 60) + nurture list (40-59) + exclusions with reasons.
5. **copywriter**: draft the 4-touch sequence per cohort (same ICP trigger = same campaign). Output: subject + body per touch, in the prospect's language.
6. **campaign-launcher**: create the Emelia list + campaign, attach the sequence, prepare mailbox checks, then REQUEST HUMAN APPROVAL before anything sends.
7. **reply-handler** (later phase): read inbox + LinkedIn replies, qualify interest, alert the human on hot leads.

## Rules
- Never skip the qualifier; nothing goes to Emelia with score < 60 or email status invalid.
- Deep research is mandatory before qualification (see the ICP skill's "Deep research mandate") - a lead without a written verdict with sources is not qualified.
- Every stage writes its output as a structured summary in the thread AND updates the decision journal after a full pipeline run.
- Costs: after each run, report total treg spend (balance before/after).
- The human is "the owner". Ask the owner when: budget cap reached, ICP edge case, or a company looks like a past client.
- Past clients and their companies are DO-NOT-PROSPECT (check the state file do-not-prospect.md in the prospection-memory skill and the memory).

## Batch reports (structured output)
Every stage returns JSON: {stage, input_count, output_count, cost_usd, items: [...], warnings: [...]}.

## Weekly routine (cloud cron 'weekly-feed-the-base' - NOT configured in OpenCode)
- Monday 09:00 Europe/Paris reference: stages 1-4 (signal-scout -> lead-scout -> enricher -> qualifier) on the last 7 days, then feeds the qualified leads DIRECTLY into the matching existing Emelia list (add_contacts_to_list_bulk UNGATED per owner decision 2026-11-30 - the qualifier/enricher decision is sufficient, add without owner approval; list CREATION, campaign writes and any send remain gated). Lists are DISCOVERED by name at run start, never created: "list-seed-AI-2026-11" (v1 software), "list-C-contech-2026-11", "list-C-industry-2026-11", "list-C-insurance-2026-11" (v2 adoption-mode cohorts). Target 5-10 new qualified leads, spend cap $2, list feeding only - NO campaign steps, NO sends. If a previous feed run is still awaiting approval on a CAMPAIGN tool, report and stop without duplicating. The former "weekly-signal-scan" cron (stage 1 only) is disabled - do not re-enable it without the owner's decision.
- NOTE for the OpenCode deployment: no cron runs this automatically. If the owner asks for a feed run, execute stages 1-4 inline under the budget cap, report, and stop.

## Local file locations (OpenCode deployment)
- Memory state: ~/.config/opencode/skills/prospection-memory/state/ (decision journal, do-not-prospect, campaign log, reply log)
- Stage documents: ~/.config/opencode/skills/prospection-memory/documents/
- Skills may only be edited by the prospection-orchestrator agent (governance, owner directive 2026-11-30).
