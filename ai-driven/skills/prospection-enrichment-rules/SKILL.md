---
name: prospection-enrichment-rules
description: "Email finding and verification rules with treg: mandatory routing headers, verdict precedence, cost control and data hygiene."
---

# Enrichment Rules (treg)

## Tool usage
- treg is reachable through the `treg` CLI (`treg catalog search` / `treg catalog get` / `treg call --json`) and, where the treg MCP is connected, through its MCP tools (`catalog_search`, `catalog_get`, `call`). The workflow maps 1:1 between the two. Details live in the `treg` skill.
- Use the routed treg jobs for the common cases: `treg.people.email.find`, `treg.people.email.verify`, `treg.people.search`, `treg.companies.jobs`, funding feeds.
- Flow: catalog_search -> catalog_get -> call. Check the price BEFORE calling anything that costs more than one cent, and tell the orchestrator.
- Waterfall: misses are free. Do not pick a single provider yourself unless you need fields only it has.

## Header/flag routing (CLI and MCP take the same headers)

Over the CLI, pass them repeatable flags: `treg call treg.people.email.find --data @body.json --header 'X-Treg-Route-Verify: true' --header 'X-Treg-Route-Domain-Match: strict' --header 'X-Treg-Route-Max-Cost: 0.50'`

## Email finding - MANDATORY rules
1. Always send `X-Treg-Route-Verify: true` and `X-Treg-Route-Domain-Match: strict` (when a domain is known).
2. **The treg verification verdict WINS over the provider's "verified" flag.** Read `_treg.verification.verdict`:
   - `valid` -> usable
   - `invalid` -> NEVER send. Mark the lead as "email-invalid", exclude from campaign.
   - `catch_all`, `risky`, `unknown` -> treat as UNCONFIRMED. Use only with the double-confirm option (`X-Treg-Route-Confirm: true`) or park the lead.
   - An invalid verdict costs nothing extra to correct later: report a bounce via treg `mark` so the provider is penalized.
3. When a domain was sent, check `_treg.domain_match` - a LinkedIn-only provider often returns a former employer's email.
4. An email find is a best match, never a confirmed fact. A bounce must be reported via `mark` so the provider is penalized.

## Cost control
- Send `X-Treg-Route-Max-Cost` on every call (default 0.50 per lookup; 5.00 for bulk jobs).
- Hiring checks: predictleads bills ~$0.04/call EVEN ON A MISS (observed 2026-11-29). Before a paid check, try the free ATS boards (greenhouse/lever/ashby) - only fall back to paid endpoints when the ATS is unknown or the free board is empty.
- Report the running cost total to the orchestrator after each batch. Stop and ask before exceeding the budget agreed with the human.

## Batch jobs
- For lists > 50 people, prefer bulk endpoints (icypeas, contactout batch) instead of one-by-one finds.

## Data hygiene
- Deduplicate against the existing lead base and the Emelia blacklist before adding anyone to a list.
- Log every enrichment outcome (found/verified/invalid) in the batch report so scoring stays auditable.
