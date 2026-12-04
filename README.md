# AI-Driven Development Workflow

A multi-tool AI coding assistant configuration system that standardizes software development workflows across OpenCode.

## Overview

This repository provides unified AI agent and skill configurations designed to:

- **Standardize development workflows** across AI coding assistants
- **Enforce architectural best practices** (Hexagonal Architecture, SOLID, TDD)
- **Provide specialized agents** for each phase of software development
- **Integrate external tools** via MCP (Model Context Protocol)
- **Support multiple technology stacks** (FastAPI, NestJS, React, K3s)

## Repository Structure

```
prompt-rules/
├── README.md
├── .gitignore                          # Excludes local/secret files (service.json, .env, .DS_Store…)
└── ai-driven/                          # The live ~/.config/opencode/ content (sanitized)
    ├── AGENTS.md                       # Global instructions for all agents
    ├── switch-config.sh                 # Switches the active agent profile (symlinks)
    │
    ├── agents/                         # ACTIVE profile snapshot (real files)
    ├── agents-cloud/                   # Profile: cloud (ollama-cloud models)
    ├── agents-spark/                   # Profile: spark (soludevtech LiteLLM models)
    ├── agents-hybrid/                  # Profile: hybrid (mixed models)
    │
    ├── skills/                         # 40 skills (+ _shared/ trace helpers) — includes the 7 outbound-prospection skills
    ├── commands/                       # 32 command shims (one per manually-invocable skill — `telegram` is loop-invoked, no shim)
    │
    ├── opencode.json                   # Main config — API keys REDACTED
    ├── opencode-cloud.json             # Alternate profile config — API keys REDACTED
    ├── opencode-spark.json             # Alternate profile config — API keys REDACTED
    ├── opencode.jsonc                  # Empty schema stub
    ├── opencode.example.json           # Agent-registry template (Anthropic models)
    ├── treg-mcp-relay.py               # treg MCP relay (TLS-fingerprint workaround → https://treg.to, port 8777)
    ├── dev.treg.mcp-relay.plist        # launchd unit that keeps the relay alive (KeepAlive)
    └── cli.json                        # TUI preferences
```

> **Secret policy**: the `opencode*.json` files are committed with `"apiKey": "REPLACE_WITH_YOUR_API_KEY"` placeholders. Never commit real API keys. Local files that contain secrets (`service.json`, `.env*`) are gitignored.

### Source of truth and sync convention

`~/.config/opencode/` is the live source of truth. To sync this repo from it:

```bash
LIVE=~/.config/opencode
REPO=ai-driven
rsync -a --delete --exclude='.DS_Store' --exclude='.git' "$LIVE/agents-cloud/" "$REPO/agents-cloud/"
rsync -a --delete --exclude='.DS_Store' --exclude='.git' "$LIVE/agents-spark/"  "$REPO/agents-spark/"
rsync -a --delete --exclude='.DS_Store' --exclude='.git' "$LIVE/agents-hybrid/" "$REPO/agents-hybrid/"
rsync -a --delete --exclude='.DS_Store' \
  --exclude='prospection-memory/state' --exclude='prospection-memory/documents' \
  "$LIVE/skills/"        "$REPO/skills/"
rsync -a --delete --exclude='.DS_Store' "$LIVE/commands/"                      "$REPO/commands/"
rsync -aL --delete --exclude='.DS_Store' "$LIVE/agents/"                       "$REPO/agents/"   # dereference active-profile symlinks
cp "$LIVE/AGENTS.md" "$LIVE/switch-config.sh" "$LIVE/cli.json" "$LIVE/opencode.jsonc" "$LIVE/opencode.example.json" "$REPO/"
for f in opencode.json opencode-cloud.json opencode-spark.json; do
  sed -E 's/"apiKey": "[^"]*"/"apiKey": "REPLACE_WITH_YOUR_API_KEY"/g' "$LIVE/$f" | \
  sed -E "s/^(.*)(\"Authorization\": \"Bearer )[^\"]*(\")/\1\2REPLACE_WITH_YOUR_TOKEN\3/" > "$REPO/$f"
done
```

> Sync caveats (since the prospection import, 2026-12-01):
> - `skills/prospection-memory/state/` and `skills/prospection-memory/documents/` hold lead data, journals and logs — gitignored, never committed.
> - MCP secrets live in `headers` (e.g. the emelia/treg `Authorization: Bearer …`), not only in `apiKey` — the second `sed` above redacts them. Verify with a grep for `Bearer` after every sync.

## Agent Profiles

The same 11 core agents exist in three profiles with different models. `switch-config.sh <profile>` repopulates `agents/` with per-file symlinks to the chosen profile's `.md` files (OpenCode does not follow directory symlinks).

| Role | `cloud` | `hybrid` | `spark` |
|------|---------|----------|---------|
| Implementation (`fastapi/nestjs/react-hexagonal`) | `ollama-cloud/glm-5.3-flash` | `soludevtech/qwen3.6-35b` | `soludevtech/qwen3.6-35b` |
| Code reviewers (`code-reviewer-*`) | `ollama-cloud/minimax-m3.1-flash` | `ollama-cloud/minimax-m3.1-flash` | `soludevtech/ornith-1.5-35b` |
| `tester-qa` | `ollama-cloud/minimax-m3.1-flash` | `ollama-cloud/glm-5.3-flash` | `soludevtech/ornith-1.5-35b` |
| `test-writer` | `ollama-cloud/minimax-m3.1-flash` | `ollama-cloud/minimax-m3.1-flash` | `ollama-cloud/minimax-m3.1-flash` |
| `security-agent` | `ollama-cloud/glm-5.3-flash` | `ollama-cloud/glm-5.3-flash` | `soludevtech/qwen3.6-35b` |
| `product-owner`, `k3s-devops` | session default | session default | session default |

"Session default" = no `model:` line in the agent frontmatter, the agent inherits the session's default model.

```bash
./switch-config.sh            # show active profile
./switch-config.sh hybrid     # switch (restart TUI sessions afterwards)
```

## Outbound Prospection Team (imported from composable-agents, 2026-12-01)

A self-contained outbound sales pipeline (Soludev) imported from the composable-agents
platform (`prospection-orchestrator` + 6 stage agents), running on OpenCode's agent/skill
machinery. **These agents are profile-independent REAL files** in `agents/` — `oc-spark` /
`oc-cloud` / `oc-hybrid` never remove them (the switch only deletes profile symlinks) — and
each pins `model: ollama-cloud/glm-5.3-flash`, so switching dev profiles does not change the
brain used for ICP scoring and copywriting.

| Agent | Mode | treg | emelia MCP | Key skills |
|-------|------|------|------------|------------|
| `prospection-orchestrator` | `all` (primary or subagent) | ✅ | ✅ **gated** (consolidations) | prospection-memory, pipeline-ops, icp, owner-profile |
| `signal-scout` | subagent | ✅ | ✖ | pipeline-ops, icp, treg |
| `lead-scout` | subagent | ✅ | ✖ | icp, treg |
| `enricher` | subagent | ✅ | ✖ | enrichment-rules, treg |
| `qualifier` | subagent | ✖ | ✖ | icp |
| `copywriter` | subagent | ✖ | ✖ | outreach-copy, owner-profile, compliance |
| `campaign-launcher` | subagent | ✖ | ✅ **gated** | compliance, pipeline-ops |
| `reply-handler` | subagent | ✖ | ✅ **gated** | compliance, owner-profile |

**Bidirectional isolation** (3 layers, identical on both machines running the pipeline):

1. **Global `opencode.json` rules (last in the permissions array, they win over the earlier
   `allow` rules)**: `emelia_*` ✖, `treg_*` ✖, shell `treg*` ✖, skill `prospection-*` ✖ —
   so no coding agent can touch Emelia, treg or the prospection skills.
2. **Prospection agent frontmatter** refines those denies: blanket `skill *` and `mcp_*` denies
   (blocking every coding skill and every other MCP server: chrome-devtools, composable-agents…),
   then the exact allows from the table above. Only the orchestrator may launch the 7 stage
   agents (`subagent` permission); it may edit only `skills/prospection-memory/**`.
3. **HITL mirror of the composable gates**: `ask` effect on
   `emelia_schedule_campaign_start`, `emelia_start_campaign`, `emelia_send_campaign_test_email`,
   `emelia_send_linkedin_reply`, `emelia_delete_campaign`, `emelia_delete_list`,
   `emelia_delete_contact`, `emelia_send_email*`, `emelia_send_draft*`,
   `emelia_remove_from_blacklist` — the owner approves every send/start/delete in the UI.
   `add_to_blacklist` stays approval-free (compliance rule).

**MCP wiring**: `emelia` MCP enabled in `opencode.json` (Bearer header — redacted on sync);
`treg` MCP enabled in `opencode.json` on BOTH machines, pointed at the local relay
(`http://127.0.0.1:8777/mcp/`, Bearer header — redacted on sync): OpenCode's Bun MCP client
gets 401'd by treg.to's TLS fingerprint check, so the relay (`treg-mcp-relay.py`, started by
launchd via `dev.treg.mcp-relay.plist`, `KeepAlive`) forwards every request — including SSE —
with Python's urllib. The treg CLI stays available as fallback (`treg*` shell allows on the
prospection agents). Agent permissions allow both (`treg*` shell + `treg_*` MCP), so the 8
agent files are byte-identical across machines.

Relay install on a new machine (after copying the ai-driven content to `~/.config/opencode/`):

```bash
cp ~/.config/opencode/treg-mcp-relay.py dev.treg.mcp-relay.plist ~/Library/LaunchAgents/
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/dev.treg.mcp-relay.plist
# put the team token (treg login) into opencode.json → mcp.servers.treg.headers.Authorization
```

**State**: `skills/prospection-memory/` = memory protocol (`SKILL.md`, loaded at STEP 0) +
gitignored `state/` (decision journal, do-not-prospect list, campaign log, reply log) and
`documents/` (inter-stage evidence files). Agents read state at step 0; only the orchestrator
writes it. Skill edits are orchestrator-only (governance, owner directive 2026-11-30).


## Specialized Agents

11 core agents per profile, each designed for a specific phase of development:

| Agent | Purpose |
|-------|---------|
| `product-owner` | Requirements analysis, acceptance criteria, user stories |
| `test-writer` | TDD tests for the detected stack (pytest / Jest+Supertest / Vitest+RTL) |
| `fastapi-hexagonal` | FastAPI backend with hexagonal architecture |
| `nestjs-hexagonal` | NestJS backend with hexagonal architecture |
| `react-hexagonal` | React frontend with hexagonal architecture |
| `code-reviewer-python` | Python code review — 6 dimensions, auto-loads matching skills |
| `code-reviewer-nestjs` | NestJS code review — 6 dimensions, auto-loads matching skills |
| `code-reviewer-react` | React code review — 6 dimensions, auto-loads matching skills |
| `tester-qa` | E2E QA (docker stack relaunch + curl/Chrome DevTools MCP) and Playwright spec transcription |
| `k3s-devops` | K3s/Flux CD infrastructure management (GitOps) |
| `security-agent` | Security questions, focused vulnerability reviews, and the full 6-phase audit/pen-test workflow via the exclusive `security-audit` skill |

### Authorization model

Every agent declares its permissions in frontmatter — **deny all skills, allow only its own**:

```yaml
permissions:
  - action: "mcp_*"
    resource: "*"
    effect: deny
  - action: skill
    resource: "*"
    effect: deny
  - action: skill
    resource: <own-skills>
    effect: allow
```

- `opencode.json` additionally scopes the built-in `plan` agent (all skills denied) and `build` agent (explicit skill allowlist).
- The `security-audit` skill is exclusive to `security-agent`: no other agent or profile allows it.
- Every agent starts with a **blocking skill gate** (STEP 0): its skills must be loaded before any file is read.

## Skills

40 skills providing specialized capabilities:

| Skill | Purpose |
|-------|---------|
| `async-nestjs-patterns` | NestJS async: Observables interop, event emitter, Bull queues, microservices, WebSockets |
| `async-python-patterns` | Python asyncio: event loop, TaskGroup, concurrency pitfalls, testing |
| `async-react-patterns` | Suspense, `use()`, server components, streaming SSR, TanStack Query |
| `book-to-skill` | Convert books/epubs into structured skills |
| `brainstorming` | Design-first workflow with visual companion and spec review loop |
| `code-reviewer` | 6-dimension review rubric (correctness, security, performance, maintainability, testability, architecture) |
| `code-simplifier` | Clarity/maintainability refactoring preserving behavior |
| `dbanalyze` | Schema analysis: SchemaCrawler lint, 1NF/2NF/3NF, Alembic migrations |
| `documentation-writer` | README + API documentation with curl examples |
| `feature-implementation` | 6-phase dev workflow (skills version) |
| `feature-implementation-agents` | Same workflow, delegating every step to dedicated agents |
| `feature-implementation-light` | Fast 4-step loop (TDD → implement → review → simplify) |
| `githubpr` | PR lifecycle: branch, commit, push, PR, CI polling (no auto-merge) |
| `gof-design-patterns` | Gang of Four design patterns reference |
| `hexagonal-nestjs-patterns` | NestJS hexagonal architecture rules |
| `hexagonal-python-patterns` | FastAPI/Python hexagonal architecture rules |
| `hexagonal-react-patterns` | React/TypeScript hexagonal architecture rules |
| `iac-review` | Terraform/Kubernetes/Flux review checklists |
| `linter` | ruff + pyright (Python) / eslint + prettier (TypeScript) |
| `loop-implementation-review` | Implementation loop wrapping feature-implementation with e2e QA + review gate |
| `loop-implementation-review-agents` | Same loop, agent-driven |
| `loop-implementation-review-agents-light` | Lightweight agent loop |
| `performance-audit` | Deep performance audit for Python and React |
| `popeyescan` | Kubernetes cluster health (Popeye) |
| `security-audit` | Cloudflare security-audit-skill: 6-phase audit/pen-test workflow (exclusive to `security-agent`) |
| `sonarfix` | SonarQube issue remediation |
| `test-writer-nestjs` | Behavioral Jest/Supertest tests on the real AppModule |
| `test-writer-python` | Behavioral pytest/httpx tests on the real FastAPI app |
| `test-writer-react` | Component/e2e Vitest + RTL + MSW tests |
| `telegram` | Telegram notifications via Bot API — loop completion (summary + PR links) and question/blocked alerts |
| `tester-qa` | Docker stack relaunch + curl/Chrome DevTools QA, Playwright transcription |
| `trivyfix` | Trivy vulnerability remediation |
| `vercel-react-best-practices` | React/Next.js performance rules from Vercel Engineering |

### Prospection skills (agent-internal — only the prospection agents may load them)

| Skill | Purpose |
|-------|---------|
| `prospection-memory` | Pipeline shared memory: load protocol (STEP 0) + gitignored state files (decision journal, do-not-prospect, campaign log, reply log) and `documents/` |
| `prospection-pipeline-ops` | The 7 pipeline stages, hard rules, batch-report format, weekly feed routine |
| `prospection-icp` | ICP v1 + v2 adoption-mode line-set, scoring model, deep-research mandate, governance |
| `prospection-owner-profile` | Yohan's identity, case studies, quick numbers + `writing-style.md` voice rules |
| `prospection-outreach-copy` | Yohan's voice, humanization hard bans, language routing, sequence design |
| `prospection-enrichment-rules` | treg email find/verify: routing headers, verdict precedence, cost control |
| `prospection-compliance` | GDPR/France cold-email rules: opt-outs, frequency caps, Emelia usage, approval gates |
| `treg` | Tool-catalog usage (4,200+ tools): routed jobs, verdicts, spend discipline — prospection agents + anyone treg permits |

`skills/_shared/` holds the trace protocol helpers shared by the loop skills. `commands/` contains one command shim per skill so each is invocable as `/skill-name`.

## Development Workflow

The `feature-implementation` skill orchestrates the full development cycle through 6 sequential phases:

```
  PHASE 1: REQUIREMENTS
  ┌──────────────────────────────────────────────────────────────────┐
  │ product-owner                                                    │
  │ Clarify requirements, acceptance criteria, edge cases            │
  └───────────────────────────────────┬──────────────────────────────┘
                                      ▼
  PHASE 2: TEST-FIRST DEVELOPMENT
  ┌──────────────────────────────────────────────────────────────────┐
  │ test-writer (python / nestjs / react, detected stack)            │
  │ Write failing tests (TDD Red-Green-Refactor)                     │
  └───────────────────────────────────┬──────────────────────────────┘
                                      ▼
  PHASE 3: IMPLEMENTATION
  ┌──────────────────────────────────────────────────────────────────┐
  │ fastapi-hexagonal / nestjs-hexagonal / react-hexagonal           │
  │ Implement using hexagonal architecture, make tests pass          │
  └───────────────────────────────────┬──────────────────────────────┘
                                      ▼
  PHASE 4: QUALITY ASSURANCE
  ┌──────────────────────────────────────────────────────────────────┐
  │ code-reviewer → security-agent (conditional focused security      │
  │ review, step 4b) → code-simplifier → linter → sonarfix → trivyfix │
  │ Review, security-check the diff, simplify, lint, fix findings     │
  └───────────────────────────────────┬──────────────────────────────┘
                                      ▼
  PHASE 5: DOCUMENTATION & VERIFICATION
  ┌──────────────────────────────────────────────────────────────────┐
  │ tester-qa → documentation-writer                                 │
  │ E2E testing (Playwright), update docs                           │
  └───────────────────────────────────┬──────────────────────────────┘
                                      ▼
  PHASE 6: OPEN PR
  ┌──────────────────────────────────────────────────────────────────┐
  │ githubpr                                                         │
  │ Branch → Push → Draft PR → CI polling → Ready (merge is manual)   │
  └──────────────────────────────────────────────────────────────────┘
                                       ▼
  PHASE 7: NOTIFY
  ┌──────────────────────────────────────────────────────────────────┐
  │ telegram                                                         │
  │ Telegram completion notification (summary + PR links)            │
  └──────────────────────────────────────────────────────────────────┘
```

Phase 4 includes feedback loops: if sonarfix or trivyfix find issues, iterate back to implementation and re-run the check.

The `telegram` skill is also used **mid-loop**: whenever the loop is blocked waiting for user input (ambiguous stack, decision needed, rejected step), it sends a Telegram question alert before waiting. Notifications are best-effort — a missing config or failed send never invalidates the completed work.

### Security auditing (optional)

For security questions, focused vulnerability reviews, or explicit full audits/pen-tests, invoke the `security-agent`. It carries the `security-audit` skill (Cloudflare's security-audit-skill): reconnaissance → coverage-led hunting waves → candidate validation → structured findings (`findings.json` validated against `report-schema.json`) → independent record verification → target-neutral report. By default it answers in guidance mode; the full 6-phase workflow and its output directory run only on explicit request.

**Loop integration (step 4b):** the `feature-implementation-agents` / `loop-implementation-review-agents` workflows delegate a **conditional focused review** to `security-agent` right after the code review — guidance mode only, scope limited to the feature diff (never a full app audit), triggered only when the change touches a security-sensitive surface (auth, endpoints, secrets, data isolation, uploads, external calls, LLM prompts, crypto). Findings persist to `<LOOP_DIR>/security-reviews/<slug>.md` behind a `SECURITY: <path|none|skipped>` pointer; any confirmed finding loops back to the implementation step.

### Brainstorming workflow (optional, before implementation)

For new features or creative work, invoke `brainstorming` before `feature-implementation`:

1. Explore project context
2. Ask clarifying questions (one at a time)
3. Propose 2-3 approaches with trade-offs
4. Present design sections, get user approval
5. Write spec to `docs/specs/YYYY-MM-DD-<topic>-design.md`
6. Automated spec review loop (subagent, max 5 iterations)
7. User reviews written spec
8. Hand off to `feature-implementation`

## Architecture & Principles

All implementation agents enforce:

### Hexagonal Architecture (Ports & Adapters)

```
┌───────────────────────────────────────────────────┐
│  INFRASTRUCTURE                                     │
│  (adapters: REST, DB, email, external services)     │
│                                                     │
│  ┌───────────────────────────────────────────────┐  │
│  │  APPLICATION                                   │  │
│  │  (use cases, DTOs, routes/controllers)         │  │
│  │                                                │  │
│  │  ┌─────────────────────────────────────────┐   │  │
│  │  │  DOMAIN                                  │   │  │
│  │  │  (entities, ports, services)            │   │  │
│  │  │  Pure language — zero external imports  │   │  │
│  │  └─────────────────────────────────────────┘   │  │
│  └───────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

### SOLID + KISS

- **SRP**: 1 class = 1 responsibility, 1 use case = 1 business action
- **OCP**: Extension via new adapters, never modify ports
- **LSP**: All implementations respect their port's contract
- **ISP**: Small, focused interfaces
- **DIP**: Use cases depend on ports (abstractions), never on adapters
- **KISS**: Direct transformations, no unnecessary abstractions, readable code over clever code

### Testing Philosophy

- **Real implementations** for all internal components (repositories, services, use cases)
- **Testcontainers** for real infrastructure (Postgres, Redis, Kafka) — no SQLite fallback, fail fast when Docker is unavailable
- **Mocks only** for outbound adapters toward external systems (APIs, email, S3, Stripe)
- **Behavioral tests from the router**: httpx AsyncClient on the real FastAPI app / Supertest on the real NestJS AppModule / RTL on the real component
- **TDD**: Write failing tests before implementation

## Supported Technology Stacks

### FastAPI (Python)

| Component | Technology |
|-----------|------------|
| Runtime | Python 3.11+ |
| Package Manager | UV |
| Validation | Pydantic V2 |
| Testing | pytest, pytest-asyncio |
| Domain | Pure Python + Pydantic |

### NestJS (TypeScript)

| Component | Technology |
|-----------|------------|
| Runtime | Node.js 20+ |
| Package Manager | pnpm |
| Validation | Zod |
| Testing | Jest, Supertest |
| DI | Injection tokens, abstract classes as ports |

### React (TypeScript)

| Component | Technology |
|-----------|------------|
| Runtime | Bun |
| Build | Vite or Next.js |
| Styling | Tailwind CSS |
| Data Fetching | TanStack Query |
| Validation | Zod |
| Testing | Vitest, React Testing Library |
| Linting | Biome |

### K3s Infrastructure

| Component | Technology |
|-----------|------------|
| Kubernetes | K3s |
| GitOps | Flux CD |
| Identity | Logto (OIDC/OAuth2) |
| Auth Gateway | OAuth2 Proxy |
| Secrets | OpenBao |
| Storage | MinIO |
| Observability | OpenObserve |
| DNS/Access | Cloudflare Tunnels |
| CI/CD | GitHub Actions |

## MCP Integrations

| Server | Type | Purpose |
|--------|------|---------|
| `chrome-devtools` | local (`npx chrome-devtools-mcp@0.21.0`) | Browser inspection and E2E testing (tester-qa agent) |
| `emelia` | remote (`mcp.emelia.io`) | Outbound campaigns, LinkedIn inbox (prospection agents only, sends gated) |
| `treg` | remote via local relay (`127.0.0.1:8777` → `treg.to`) | Tool catalog: people/company enrichment, signals (prospection agents only) |

## Installation

### 1. Copy the configuration

```bash
# From this repo into your OpenCode global config
cp -r ai-driven/agents-cloud ai-driven/agents-spark ai-driven/agents-hybrid ~/.config/opencode/
rsync -a ai-driven/skills/  ~/.config/opencode/skills/
rsync -a ai-driven/commands/ ~/.config/opencode/commands/
cp ai-driven/AGENTS.md ai-driven/switch-config.sh ai-driven/cli.json ~/.config/opencode/
cp ai-driven/opencode.json ~/.config/opencode/opencode.json
```

### 2. Set your API keys

Edit `~/.config/opencode/opencode.json` and replace every `REPLACE_WITH_YOUR_API_KEY` with your real provider keys (LiteLLM, Ollama Cloud…). Never commit the file with real keys back to this repo — the sync convention above re-redacts them.

### 3. Activate a profile

```bash
chmod +x ~/.config/opencode/switch-config.sh
~/.config/opencode/switch-config.sh cloud   # or spark / hybrid
```

Restart your OpenCode TUI sessions to reload the agent list.

## Customization

### Adding a new agent

Create a markdown file in `ai-driven/agents-<profile>/` with the frontmatter used by the existing agents (description, model, mode, permissions with deny-all + own allowlist), then run `switch-config.sh <profile>`.

### Adding a new skill

Create a directory in `skills/` with a `SKILL.md` (frontmatter: `name`, `description`), add a command shim in `commands/`, and allow it in the agents that need it (keep deny-all as the default for every other agent).

## Resources

- [OpenCode Documentation](https://opencode.ai/docs)
- [Cloudflare security-audit-skill](https://github.com/cloudflare/security-audit-skill)
- [Model Context Protocol](https://modelcontextprotocol.io/)
