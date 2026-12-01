---
name: prospection-memory
description: "Prospection agents' shared memory: decision journal, do-not-prospect list, campaign log, reply log, and the documents/ folder holding inter-stage evidence. Load FIRST in every prospection agent session; read the state files before qualifying, adding contacts, drafting copy or acting on campaigns/replies."
---

# Prospection Memory (OpenCode local)

This skill holds the pipeline's persistent state. It replaces the composable-agents memory
system (memories/decision-journal.md, memories/do-not-prospect.md, …) and the
/agents/prospection-orchestrator/documents/ store.

## Files (absolute paths, identical on all machines running the pipeline)

- `~/.config/opencode/skills/prospection-memory/state/decision-journal.md` — ICP + pipeline
  decisions and learnings, newest first. The ORCHESTRATOR appends one entry per full pipeline
  run (cost, verdicts, learnings). Children NEVER edit it.
- `~/.config/opencode/skills/prospection-memory/state/do-not-prospect.md` — past/current
  Soludev clients + opted-out domains. READ IN FULL before any stage 2-4: a company on this
  list is never prospected, never added to a list, never replied to.
- `~/.config/opencode/skills/prospection-memory/state/campaign-log.md` — one row per campaign
  (Emelia campaign id, status, counts, learnings). READ before acting on any campaign; append
  after creating or materially modifying one (orchestrator, on the launcher's report).
- `~/.config/opencode/skills/prospection-memory/state/reply-log.md` — per-reply qualification
  log (INTERESTED / NOT_NOW / OPT_OUT / NEGATIVE / NOISE + re-engagement dates). The
  reply-handler appends after every check.
- `~/.config/opencode/skills/prospection-memory/documents/` — stage outputs as files
  (signal lists, research cards, lead lists, sequences, campaign plans). The orchestrator
  saves each stage's output here BEFORE delegating the next stage, and passes exact file
  paths in the task prompt. Snapshots of platform state are written here too.

## Rules (adapted from the composable governance, owner directive 2026-11-30)

1. **Load order**: every prospection agent loads THIS skill first, then its mandated skills,
   then reads the state files relevant to its stage (see per-agent prompts). Print
   `SKILL_LOADED: <names>` after loading.
2. **Orchestrator-only writes to this folder**: children read the state files but never write
   them. A child's claim that the journal or skills were updated is void unless the
   orchestrator verifies the file on disk.
3. **Never trust a summary over the stored file** — read documents/ back before acting on a
   previous stage's output (two stages ran on empty context on 2026-11-29 and were re-run at
   real cost).
4. **DNP is authoritative on both read and write**: any dedupe/opt-out decision cites
   do-not-prospect.md; the orchestrator adds opted-out domains to it IMMEDIATELY (same turn
   as the Emelia blacklist call), with the date.
5. Paths are the same on every machine running this pipeline (laptop and macmini-soludev).
   State files are local snapshots that can diverge between machines — do not claim
   cross-machine consistency of the journal; the most recent run's machine holds the newest
   state.
