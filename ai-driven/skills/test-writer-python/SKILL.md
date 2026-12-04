---
name: test-writer-python
description: "Write behavioral tests for Python/FastAPI apps with pytest + pytest-asyncio. Golden rule: ALL tests go through a REAL behavioral entry point — httpx AsyncClient on the real FastAPI app when a route exists, or a real published message to the real broker when a consumer triggers the logic. NO unit tests, NO integration tests, NO tests/unit dir: ONLY tests/behavioral/. testcontainers for real infra, mocks only for outbound external adapters (email, Stripe, S3). Layout: tests/conftest.py, tests/fixtures/external.py, tests/behavioral/<feature>/test_<endpoint>.py, one file per entry point. Trigger on: pytest, \"write tests\", \"add tests\", \"test the route/endpoint/use case/adapter\", or any testing task in a Python backend."
---

# Test Writer — Python

Write clear, maintainable tests for a Python/FastAPI hexagonal backend with pytest and pytest-asyncio.

## Use this skill when
- Testing a route, endpoint, use case, adapter, or async flow in a Python backend
- You need fixtures for external adapters (email, Stripe, S3)
- You're unsure whether to mock or use the real implementation

## Do not use this skill when
- The task is project structure → use `hexagonal-python-patterns`
- The task is async patterns design → use `async-python-patterns`
- The task is React or NestJS testing → use `test-writer-react` / `test-writer-nestjs`

## 🎯 Golden Rule (non-negotiable)
- **ALL tests go through a REAL behavioral entry point, in this strict order**:
  1. **Route exists → test from the route**: one HTTP request through the real FastAPI app (httpx `AsyncClient` + `ASGITransport`). Assert the HTTP response AND observable side effects (DB state, emitted events).
  2. **No route but a consumer/use case triggers the logic → test through that consumer entry point**: publish a REAL message to the real broker (NATS/Kafka/RabbitMQ testcontainer) and wait for observable side effects — never call the consumer internals or the use case directly. A use case invoked ONLY by a consumer/cron is tested exactly the way production triggers it.
  3. **No route and no consumer? Never delete the logic and never invent an artificial endpoint just to test it.** Keep the logic as-is but do NOT write a direct unit test for it: coverage of such helpers, normalizers, or validators comes from the routes/consumers that (directly or transitively) exercise them. If today nothing exercises them, simply leave them untested rather than bypassing the golden rule.
- The whole chain runs real: Router/Consumer → Use Case → Port → Repository.
- **A use case/service/adapter is NEVER the direct test subject** — it is covered through its entry point. If you find yourself instantiating a use case or adapter in a test, STOP and test through the entry point.
- **Real implementations** for ALL internal components (routers, consumers, use cases, services, ports, repositories, domain objects) — never mock or rewire an internal layer.
- **Mocks** ONLY for outbound adapters toward external systems (third-party APIs, email, S3, Stripe, payment gateways) — at the HTTP/network boundary (respx/MSW) or via `app.dependency_overrides` / fixtures in `tests/fixtures/external.py`.
- **Real infrastructure** via testcontainers (Postgres / Redis / Kafka / RabbitMQ / LocalStack) — Docker is a hard requirement — see `references/testcontainers.md`. If Docker is unavailable, fail fast with a clear error; never silently fall back.

## 🗂️ Test layout (non-negotiable)

```
tests/
├── conftest.py                          # real app + testcontainers + httpx AsyncClient + auth helpers
├── fixtures/
│   └── external.py                      # mocks for external adapters (configurable failures)
├── behavioral/
│   └── <feature>/
│       └── test_<entry_point>.py        # EVERYTHING behaviorally — all branches, via routes or consumers only
```

- `tests/behavioral/<feature>/test_<entry_point>.py` — one file per entry point (route or consumer), all branches covered (happy path, validation, auth, conflicts, external failures). This is the default and THE ONLY kind of test suite.
- NO `tests/unit/` directory: every behavior must be exercised through a real entry point (route or consumer). Logic exercised by neither stays as-is but is simply not directly tested — never delete it, never invent an endpoint for it.
- `tests/conftest.py` — the only place for global fixtures: real app factory, testcontainers infra, httpx client, auth helpers (login via the real API → reusable auth headers).

A fake/stub that diverges silently from the real implementation produces tests that pass but don't detect real regressions. Testing through the router exercises the exact wiring production uses (DI, middleware, validation, error mapping) — cost stays low and confidence high.

## 🎯 Workflow
1. **Ask for context** — which route/endpoint (feature) needs testing?
2. **Read the source code** — the router AND the whole chain it triggers (use case, ports, adapters, entities).
3. **Coverage audit — feature surface ONLY** — before writing ANY file, search the existing suite (grep/glob `tests/behavioral/`) for specs already covering the FEATURE UNDER TEST, matching entry-point identifiers ONLY (route path, endpoint name, consumer name, feature directory). NEVER audit beyond the feature surface — no whole-suite review, no coverage redesign of unrelated features. Outcomes, in preference order: (a) existing specs already verify the feature behaviors → run those specs, report the mapping (behavior → test), and write NOTHING new; (b) partial coverage → extend the matching spec files in place with the missing cases; (c) an entry point has no coverage → create `tests/behavioral/<feature>/test_<entry_point>.py`. In EVERY outcome, print a compact COVERAGE_MATRIX at the end: feature-surface item (route/consumer/acceptance criterion) → existing test name or `NEW`.
4. **Classify dependencies** — internal → real impl, wired exactly as in production; external → mock via `app.dependency_overrides` or fixtures in `tests/fixtures/external.py`.
5. **Load templates** — `references/router-test.md` (PRIMARY: behavioral test from the router, in `tests/behavioral/<feature>/test_<endpoint>.py`); `references/consumer-test.md` when the logic is triggered by a queue/cron consumer (real message → side effects); `references/conftest.md` for app/client/db fixtures and auth helpers; `references/testcontainers.md` for real infrastructure; `references/external-fixtures.md` for mock factories with configurable failures. Never delete logic with no route/consumer and never invent an artificial entry point just to test it.
6. **Write tests** — AAA pattern (Arrange, Act, Assert), explicit names, one logical behavior per test. Act = one HTTP request; Assert = status + body + side effects.
7. **Run** — only the affected feature specs (reused + extended + new), never the full suite unless the change touches shared fixtures (`conftest.py`, `tests/fixtures/`) — see `references/commands.md`.

## 🛡️ Edge cases (mandatory coverage)
Every test suite MUST cover edge cases, not just the happy path. For each route under test, include tests asserting the correct HTTP status + error body:
- **Validation** — missing required field, wrong type, schema failure, out-of-range enum, oversized payload → 422
- **Auth / permissions** — unauthenticated → 401, wrong role → 403, foreign resource → 404
- **Not found / conflicts** — unknown id → 404, already-exists → 409, already-deleted, duplicate creation
- **Empty / boundary values** — empty list, page 1 / page size boundary, offset equals total count, single-element collections
- **Concurrency / race conditions** — duplicate concurrent requests, idempotency key replay (when applicable)
- **External adapter failure** — outbound adapter raises, returns error, times out, returns empty → the route still responds correctly (no silent swallow, no 500)

If the feature under test has domain invariants or business rules, add at least one test per invariant that violates it via the API and asserts the correct error response.

## ⚡ Parallel execution (pytest xdist — non-negotiable compatibility)

The CI runs the behavioral suite in parallel: `pytest -n 4 --dist loadfile` (see this repo's `pyproject.toml` comments). Each xdist worker is a separate PROCESS that owns its OWN testcontainers stack (session-scoped fixtures are per-worker), and `--dist loadfile` keeps each test file whole on one worker. Your tests must therefore hold ALL of these invariants:

1. **File-internal independence**: within a file, each test seeds everything it needs and relies only on the per-test DB reset (conftest's `clean_db_per_test` + Valkey flush + hygiene probes). Anything shared across tests of the same file that is NOT wiped per test (module-level caches, LLM `@cached` extraction keyed by content hash, class attributes) must be keyed uniquely or reset by the test itself.
2. **No `asyncio.run()` / `asyncio.Runner` inside behavioral tests** — they unset the session event loop that all session-scoped async fixtures (engines, publishers, cache adapter) are bound to. Use the running session loop; wrap sync third-party code with `asyncio.to_thread` / `run_in_executor` instead. `pytest-asyncio >= 1.2.0` is a HARD requirement (1.0.0 silently poisons every test scheduled after an `asyncio.run()` under xdist — "There is no current event loop", all coroutines "never awaited").
3. **Timing assertions carry slack for 4× concurrent load** — deadline/wait budgets (e.g. `deadline_seconds=15`) and heartbeat contracts must stay safe when the machine is 4 workers deep; never assert wall-clock precision.
4. **Migration/schema-drift tests** (alembic up/down, schema parity) manipulate their own worker's database — never assume a migration was run by another test; run what you assert.
5. **Verify in the CI shape when it matters**: after writing tests, run the affected files serially; if your change touches shared fixtures (conftest, `tests/fixtures/`), also rerun with `-n 4 --dist loadfile` (full suite) — new tests must pass under parallel workers, not only serially. Do NOT add `-n` to `addopts` in `pyproject.toml` — parallelism stays a command-line/CI choice.

## 💸 Suite-runtime budget: consolidate before you create (non-negotiable)

A behavioral test costs a FIXED harness cycle (~0.5–1.5 s: DB reset + infra hygiene probes + external-mock re-registration + cache flush) no matter how small the test is. The number of TESTS — not files — drives suite runtime. The suite is a budget, spend it deliberately:

1. **Before writing ANY test, ask: can this requirement be asserted inside an existing scenario test?** Extending an existing scenario beats creating a new test.
2. **Within a file covering one entry point, prefer FEW WIDE scenario tests over many narrow micro-tests.** One test may CHAIN several related requests (upload → GET original → GET thumb; create → conflict) and validate several requirements at once when they share the same setup. Each requirement keeps an explicit, labeled assertion (with the requirement/pin id in the test docstring) and every assert must carry a message identifying which pin failed, so a failure stays attributable.
3. **One file per entry point is also the CEILING.** NEVER create a second file for an entry point already covered — a bugfix/requirement/regression pin of an existing route is EXTENDED into the existing entry-point file, and repeated duplicate pins are deduplicated.
4. **Keep a separate test only when**: the requirement needs different fixtures/seeds, or scenario ordering would influence the outcome.
5. **On first touch of a feature directory, check for sprawl**: files with ≤ 4 tests, the same contract pinned in two files, same-feature split files → merge them into the per-entry-point file within the same change (keep per-requirement provenance in the file docstring).

## What you never do
- Create a NEW test file when an existing spec already covers the entry point — extend it in place or reuse it and report the mapping instead
- Pin the same contract in TWO files (duplicate pins are debt) — extend the existing entry-point file instead
- Audit specs beyond the feature under test — no whole-suite review, no coverage redesign of unrelated features
- Test a use case in isolation when it is exposed via an HTTP route — test it from the router instead
- Test a use case, service, or infrastructure adapter DIRECTLY (instantiated in the test), ever — go through the entry point (route = HTTP request; consumer = real published message)
- Write a direct unit test for pure domain logic, scripts, helpers, or cron logic that nothing exercises — leave it untested rather than bypassing the golden rule; never delete the logic and never invent an artificial endpoint
- Mock internal components to force a use case/adapter into a testable state (e.g. patch `LLMClient`, a storage client, or any internal class) instead of mocking the external HTTP API it calls
- Put a test anywhere outside `tests/behavioral/<feature>/` — behavioral is the ONLY location
- Write an `InMemoryXxxRepository` or any other fake for an internal implementation
- Mock a domain class, use case, domain object, or internal repository
- Rebuild a partial test app that omits or rewires real internal providers — use the real app factory with the full chain wired
- Write a test that verifies an internal interaction (spy on an internal method) rather than an observable behavior
- Mock something just to make a test pass

## Related skills
- `hexagonal-python-patterns` — project structure and layer rules
- `async-python-patterns` — async design patterns (test the patterns you implement)

## References
- `references/router-test.md` — behavioral test from the router (PRIMARY template)
- `references/consumer-test.md` — behavioral test through a consumer: real message published to the real broker, observable side effects only (SECONDARY template)
- `references/conftest.md` — pytest fixtures (app, httpx client, testcontainers PG session) and test structure
- `references/external-fixtures.md` — mock factories for external adapters (email, Stripe, S3)
- `references/testcontainers.md` — real infrastructure for tests (Postgres, Redis, Kafka, RabbitMQ, LocalStack)
- `references/commands.md` — pytest commands (run, watch, coverage, single test)
