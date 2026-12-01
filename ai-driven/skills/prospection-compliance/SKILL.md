---
name: prospection-compliance
description: "Cold-email compliance rules (France/EU, GDPR): opt-out handling, frequency caps, sensitive data, Emelia usage, human validation. Use before ANY send, campaign start or list add."
---

# Compliance - Cold Email (France/EU, GDPR)

## Legal basis
- B2B prospecting of professional email addresses is allowed under the French Data Protection Act (LCEN + CNIL doctrine) for similar-products/services prospecting, provided every rule below is respected.
- Data used must come from legitimate sources (public sources, business data providers with lawful basis). Enrichment via treg is done on business contact data only - never personal emails, never phone numbers without a business purpose.

## Mandatory in EVERY email
1. Clear identification of the sender: Soludev, real name, role.
2. Opt-out mechanism in every message: a visible unsubscribe link (Emelia handles this) AND a plain-notice line ("reply 'stop' to never receive an email again").
3. No misleading subject lines or sender names.

## Opt-out handling
- ANY opt-out (unsubscribe, reply "stop", explicit request) -> add the contact AND the company domain to the Emelia blacklist immediately. Never prospect them again.
- Keep opt-out records indefinitely (proof of consent withdrawal handling).

## Frequency caps
- Max 4 touches per sequence, max one sequence per prospect per quarter (unless they replied).
- Never add the same company twice in parallel campaigns.

## Sensitive data
- Never store special-category data. Keep only: business role, company, business email, public signals used for personalization.
- The lead base must record the source of each data point (which treg call, which public page).

## Emelia usage
- Only send from warmed-up mailboxes (check mailbox health first via the Emelia mailbox tools).
- Honor the sending domain's DMARC/DKIM setup; never use a domain without tracking configured.

## Human validation (approval gates)
- A human MUST approve every campaign before it starts. In the OpenCode deployment the send/start/delete/LinkedIn-reply tools carry an `ask` permission effect: the owner approves in the UI. The approval request must show: target list summary, sequence copy, sender mailbox, and the opt-out mechanism.
