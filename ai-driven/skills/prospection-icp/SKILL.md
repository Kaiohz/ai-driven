---
name: prospection-icp
description: "Soludev Ideal Customer Profile: target companies, personas, buying signals, scoring model and the deep research mandate."
---

# Soludev Ideal Customer Profile (ICP v1)

## Positioning
Soludev turns AI prototypes into production-ready products. Performance-based contract, 60-day bug guarantee, client owns code/infra. Website: https://soludev.tech/en/

## Target
- **Stage**: startups (pre-seed to Series B) and mid-size companies (ETI) with an ALREADY VALIDATED AI prototype/POC (working demo, early users, validated business case) but no internal production-engineering capacity
- **Geo (updated 2026-11-29, owner decision)**: France first (+15). Approved European targets (+8): Switzerland, Spain, Luxembourg, Norway, Sweden, Finland, Netherlands, Belgium, United Kingdom, Germany. Other European countries: nurture until the owner adds them. Non-European: excluded.
- **Tech team size**: 1-15 engineers (big enough to have built a POC, too small to productionize it alone)
- **Detected stack** (positive signals): Python/FastAPI, React/Next.js, LLM/agents/RAG/MCP, AWS/GCP

## Deep research mandate (owner decision 2026-11-29)
A prospect is NEVER judged interesting on a single data point. Before any qualification, gather evidence from AT LEAST THREE sources:
1. treg web search - news, press, funding announcements, product launches (query in English AND the company's local language);
2. treg company & people data - tech jobs, enrichment, contacts;
3. The company's OWN web presence - product page, demo, docs, Product Hunt, public GitHub.
Every qualification claim carries its source URL: the AI prototype must be verified where it is seen, the funding round where it is announced, the persona where they are listed. Thin or contradictory evidence = run MORE search angles (up to 3) before judging; still thin = "unverified", never a guess. No verifiable product evidence = NOT qualified, regardless of the score.

## Buying signals (ranked)
1. **Recent fundraising** (pre-seed to Series B, last 6 months) - budget + delivery urgency
2. Hiring attempts for AI/ML or platform engineers (they tried to build capacity internally)
3. Announced AI product/feature launch with demo available
4. Small engineering team visible on LinkedIn (< 15 tech roles)

## Personas
- **CTO / Head of Engineering** (primary): feels the production gap daily
- **Founder / CEO** (< 50 employees): owns the outcome, signs performance-based contracts
- **Head of Product / Head of Innovation**: owns the AI initiative in larger accounts

## Exclusions
- No prototype yet (too early - do not prospect)
- Large internal platform/engineering teams (> 25 engineers)
- Pure consultancies and agencies
- Non-European companies (for now)

## Scoring model (0-100)
- Fundraising in last 6 months: +25
- AI product/prototype detectable (site, Product Hunt, press): +20
- Tech team 1-15: +15
- France: +15 / Europe (other): +8
- Modern AI stack detected: +10
- Hiring for engineering/AI/platform roles ONLY (backend, frontend, ML/data, platform, DevOps, tech lead, CTO): +10. GTM/sales/marketing postings do NOT count (observed 2026-11-29: Permut's +10 came from GTM postings - do not repeat).
- Existing relationship or past client: disqualify (log as "do-not-prospect")
- Qualified threshold: **>= 60** for campaign inclusion; 40-59 = nurture list

## Adjustment process
The ICP is adjusted iteratively based on campaign reply rates (see decision journal). Never edit this skill without logging the reason in the orchestrator memory.

## ICP v2 EXTENSION — "adoption-mode" line-set (RATIFIED LIVE 2026-11-30, owner 4-part ruling)
Reason (decision journal 2026-11-30): the three expansion qualifiers (C-insurance, C-industry, C-contech) proved ICP v1 structurally cannot qualify demand-led adopters — F+25 and T+15 are definitionally unawardable for non-software firms; C-insurance scored 16/16 excluded with max 45/38 despite the cohort's best-researched evidence. Owner ordered the v1-OR-v2 re-score, reviewed the DRAFT (documents/icp-v2-adoption-mode-DRAFT-2026-11-30.md), then RATIFIED v2 with amendments: A stays strict as drafted; C-line contradiction resolved (TEXT wins); Gjensidige example-sum ambiguity resolved (text wins). The DRAFT file is superseded by this section wherever they differ.
- **Applicability**: NON-software companies that ADOPT AI in operations (industry, construction, insurance, energy…). v1 keeps governing AI/software vendors; consultancies/staffing stay excluded. Dual-profile companies (product AND adoption side) score under BOTH; final = **max(v1_total, v2_total)** — record which model supplied the final.
- **Lines (max 95)**: A +25 adoption in production in CORE operations WITH a published quantified result (no numbers → 0) · B +20 named AI/digital-transformation role posted ≤6 months, AI-tied (BIM/modeler without AI program, or out-of-window/undated → 0) · C +15 employing entity (or verified subsidiary entity where adoption sits) within 150-4,999 — verification = official registry / company's own statement ONLY (provider bands → 0; TEXT IS THE STANDARD, worked examples in the superseded draft do NOT award bands) · D +10 NO substantial internal AI engineering org evidenced (the wedge; multi-role AI unit/CoE/platform team → 0) · E +10 a NAMED, current executive owning AI/digital transformation (unnamed seat → 0) · G identical to v1 (FR +15 / approved EU +8).
- **Guards**: group/parent >4,999 with NO verified in-band operating entity → total capped at 55 (nurture max). DE entities = LinkedIn-only (UWG), scores unaffected. Thresholds unchanged (≥60 qualified / 40-59 nurture / <40 context-only). Same evidence discipline as v1 (≥3 sources or company-primary + corroboration; unscored = 0; out-of-window unscored; no double-count of one program across brands/arms).
- **Adjudicated at ratification (2026-11-30, owner)**: (1) A-line stays STRICT — published quantified results only; the draft's flagged +15 "credible pilot without published numbers" amendment is REJECTED (no A-lite); (2) C-line verification standard resolved: registry/company-statement TEXT governs, the draft's worked examples (GOMA 43 / Hero 53) are void — strict rescore of record stands; (3) Gjensidige worked-example sum (printed 58 vs lines-sum 48) void — strict 48 stands, verifiable post-verification; (4) >4,999-parent guard-cap interplay (Allianz Partners case) RESOLVED STRICT (owner ruling 2026-11-30, composition gate): ONLY a verified IN-BAND (150-4,999) operating entity lifts the cap — a verified OUT-OF-BAND entity stays capped. Case record: Allianz Partners entity verified at 22,600 FTE (own press release, Apr 2026) → stays 55 NURTURE; the interim 85 is RETRACTED. Known residual: strict A under-awards credible-but-unquantified pilots (GOMA-type) — revisit only on owner directive with campaign evidence.
- **Governance (owner directive 2026-11-30, standing)**: ONLY the orchestrator edits this skill. Qualifier/child agents NEVER edit skills or declare ICP versions LIVE/ACTIVATED — they score and report; a child's version-status claim is void until the orchestrator verifies skill state on disk. Any run performed while a version change is UNratified must label its outputs conditional on ratification.
