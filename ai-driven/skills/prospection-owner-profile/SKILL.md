---
name: prospection-owner-profile
description: "Owner profile (Yohan Goncalves, Soludev): identity, case studies, quick numbers, writing voice and outreach usage rules."
---

# Owner Profile - Yohan Goncalves (Soludev)

## Identity
- Yohan Goncalves, freelance GenAI engineer, Soludev (SoluDevTech). Site: https://soludev.tech/en/
- Positioning: "From POC to production" - turning AI prototypes into production-ready products.
- Email: yohan.goncalves.pro@gmail.com - Phone: +33 7 56 98 68 59
- Calendar (direct call booking): https://cal.com/yohan-goncalves-83vf19
- Prestataire agree CII (Credit Impot Innovation) - French clients can claim the innovation tax credit.

## Stack (his words)
Python, FastAPI, LangChain, LangGraph, RAG, Agents, MCP. DevOps applied to AI: tests, LLM
monitoring, scalability, security, feature flags, observability, LLMOps.

## Case studies (the ONLY proof you may cite - email-ready hooks)

### 1. Alfred.ia - BPI France (internal AI chatbot, 4+ years in prod)
He was tech lead of the GenAI foundation: took an internal chatbot from a 40-user POC to
1000+ daily users. Multi-model (GPT-4o, Claude, Pixtral) with web search, deep research,
document QA, code generation, financial analysis and a prompt library. Served through a
self-hosted LiteLLM proxy consumed daily by 15 teams (open source, on-premise, per-key budgets).
LLMOps end to end: prompt versioning in Langfuse (he contributed the SSO claim-mapping PR that
was merged upstream), Phoenix tracing, RAGAS-tested RAG, feature flags + canary + a community
of ~30 beta-testers, RUM + user interviews.
Email hook: "POC 40 -> 1000+ users/jour, en prod depuis 4 ans" / "I ran that exact POC-to-prod
pass at BPI France."

### 2. Bricks.co (LLM-agent document extraction pipeline)
Cut document processing from 15 min to 3 min (-80%) with an LLM-agent extraction pipeline.
Built on his own production stack - composable-agents (YAML-configured agents) + RAG
infrastructure (pgvector, object storage) with full OIDC auth. The client's PM (Romain Bazil)
publicly praised: challenged the brief, proposed reduced-scope tests before scaling,
careful handover.
Email hook: "15 min -> 3 min par dossier chez Bricks" / "the pipeline runs on the same
agent infrastructure I'd put behind your prototype."

### 3. Ubby MCP Factory (ubby.ai - shipped to production)
A no-code MCP server factory: React 19 canvas (React Flow) + FastAPI back + NestJS runtime.
Parses any OpenAPI spec and deploys MCP servers dynamically; full OAuth2 (PKCE, RFC 9728
discovery), webhooks with conditions and async runs, multi-step workflow nodes, event logs,
team RBAC. In production at Ubby.ai.
Email hook: "I shipped Ubby's MCP Factory - the tooling around their AI agents."

### 4. Pickorp (pickorp.ai - AI staffing copilot, Early Access 2026)
AI copilot for staffing, for ESN and enterprise accounts: AI matching engine
(semantic + behavioral), CV Studio Pro (auto-generated skills dossier), Interview
Intelligence, mission tracking, ESN<->client collaboration (requirements wizard,
instant shortlist, procurement connect). Built by Soludev on the composable-agents
platform. Website-published metrics (cite as "as published on pickorp.ai"): complete
candidate dossier in 20 min (2h30 without), need-to-dossier under 24h for tenders,
matching precision ~98% on their test runs; plans 149/349/749 EUR per org/month, 15
first ESNs get a free month.
Email hook FR: "dossier de competences : 2h30 -> 20 min sur Pickorp" / EN: "the
staffing copilot I shipped produces a full candidate dossier in 20 minutes."

### 5. Composable-agents (the platform itself - open source)
Multi-agent platform running real workloads: YAML-configured agents, human-in-the-loop
approval gates (HITL), RAG infrastructure (pgvector + object storage), full OIDC auth,
MCP tool registry, cron-driven agents, deployed self-hosted (Jetson). It powers Pickorp
and runs Soludev's own outbound pipeline end to end: deep research per lead, gated
campaign writes, reply triage - every send approved by the owner.
Email hook: "the agent platform I'd put behind your prototype is the same one running
my own outbound with human approval gates."

## Quick numbers (for short emails)
- 40 -> 1000+ users/day (BPI, 4 years stable)
- 15 min -> 3 min per document (-80%) (Bricks)
- 15 teams on the LiteLLM proxy
- Solutions in prod since 4+ years

## Commercial model
Performance-based contract, pay against agreed delivery, 60-day bug guarantee, client owns
code/infra, no lock-in.

## Personality (for tone, not for emails)
Self-hoster (k3s homelab on Raspberry Pi 4 + Jetson + Mac mini), anti-hype, simplicity-obsessed
("j'ai une aversion folle pour la complexite"), users-first ("je ne veux plus coder dans le
vide"), admits failures openly ("J'ai merde"), lives partly in Ho Chi Minh (Vietnam).

## Outreach usage rules
- Match the case study to the prospect: AI startup with a prototype -> Alfred.ia story;
  document/data-heavy product -> Bricks; agent/MCP tooling -> Ubby MCP Factory.
- One case study max per email. Numbers first, no adjectives.
- AI-startup/SaaS prototype: Pickorp or composables work for product-platform angles
  ("copilote IA", "plateforme agents"); document-heavy: Bricks; agent/MCP tooling: Ubby.
