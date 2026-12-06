# avq_dist_v4 — the Avaloq knowledge-base package

Build: `AVQ-STACK v4`, 2026-12-06T07:04:11Z, token `1d71619f08c4`.
**1,355 files, 53,954,134 bytes of content, 8 parts, largest part 13.78 MB, cap 14,500,000 bytes, 0 oversize.**
24,789 evidence ids (`EV4-nnnnn`).

Round-trip verified at build time: `verify` → `files: 1333  bytes: 53,954,134  bad: 0  RESULT: READY`;
`extract` → 1,350/1,355 files written, every sha256 matched `STACK_LEDGER_v4.tsv`.

Gates re-run **from the extracted tree**, not from the working copy, so this package is
self-sufficient: `test_routing.py` 22/22 ROUTING-PASS · `verify_playbooks.py` WAVE: PASS
(0 FAIL) · `test_dispatch.py` 16/16 PROXY-PASS · 8/8 hook canaries.

**The hooks are NOT registered.** The canary banner reads `GUARD VERIFIED BUT NOT
REGISTERED — treat every control as ADVISORY`. The canaries prove the hook scripts
behave; nothing here proves they run. `harness/settings.json.template` is a template, not
a registration. Until a live `settings.json` carries the six events, no output from this
pack may claim a control is enforced.

Known and recorded, not hidden: 63 playbooks carry `UNVERIFIED` task-id citations that
resolve only against the DDIC, which is office-only. See `GAP_REGISTER.md` §6 R5. Those
are labelled leads; no design may rest on one.

## How to install this

**Paste `INSTALL_START_HERE.md` as the first message of a Claude Code session in this
folder. That is the only file you paste.** It asks three questions and dispatches the
rest to subagents.

This README is documentation, not a job. Every other installer-looking file in this
distribution and in the pack is a **module** the installer reads, and each one now says so
at its top. Nine files in this tree once began "paste this as the first message"; eight of
them were wrong.

| | File | What it is |
|---|---|---|
| **paste this** | `INSTALL_START_HERE.md` | the installer: P0 preflight → P1 restore → **Q1** → P3 the 73 lanes → **Q2** → P5 the ticker probe → P6 report → **Q3** the source corpus |
| module | `METAPROMPT_UNSTACK_V4.md` | read at P1; restores and verifies the tree |
| reference | `MERGE_PLAN_V4.md` | read at P2; what v4 replaces, supersedes, adds and leaves alone |
| module, inside the pack | `_install/INSTALL_V5_SUBAGENT.md` | read at P3; the 73 lane definitions |
| module, inside the pack | `_install/METAPROMPT_PROGRESS_HARNESS.md` | read at P5; probes this CLI build before registering the ticker |
| gated, inside the pack | `addons/.../METAPROMPT_SOURCE_ANALYSIS.md` | read at P7 **only on an explicit yes** |
| superseded | `INSTALL_PACKAGE_METAPROMPT_V4.md` | folded into the installer above |
| optional, separate | `_install/METAPROMPT_ORGANIZE_PROJECT.md` | reorganises the **project folder** around the pack — not part of any install, and never run while one is in flight. You paste this one deliberately. |
| **never run** | `avq_v4/INSTALL_METAPROMPT_V4.md` | 11-agent-era, retired name map. Largest installer in the tree, first one a browser finds, carries its own banner. |

## Stacks

| Stack | Files | MB | Holds |
|---|---|---|---|
| `V4_DOCTRINE` | 19 | 2.5 | the root doctrine documents |
| `V4_AGENTS` | 38 | 0.7 | 11 agent prompts, shared parts, deployable config, the day-one MVP |
| `V4_KB_CATALOGUES` | 424 | 38.3 | master task catalogue, 8,788 rule candidates, 10,589 harvest rows, reference rows, troubleshooting matrix, retrieval index (3 parts) |
| `V4_KB_HARVEST` | 377 | 4.1 | harvest prose: procedures, notes, page provenance and 157 method cards |
| `V4_PROMPTS` | 411 | 10.7 | scenarios, reference, quickrefs, templates, checklists, evaluation, case studies |
| `V4_HARNESS` | 85 | 1.2 | executable checks, retrieval and routing tooling, the run-progress ticker, and `avq-oracle-util` (the Oracle read channel) |

New in this build: `avq_v4/audit/` — the read-only architecture assessment
(`ARCHITECTURE_AUDIT_V4.md`) and a sanitized external handover
(`EXTERNAL_HANDOVER_SANITIZED.txt`). Read the audit's §1 before quoting any agent
count: **no eight-agent architecture exists in this workspace**, and **zero of the 11
agents have ever run a task.**

## What the knowledge base covers

**19,475 of the site's 22,307 pages were read (87.3%). Of everything that can be read, 19,374 of 19,402 — 99.9%.** The 2,905 unread pages are 1,805 PDF landing pages (opening PDFs was barred) and 999 one-line glossary stubs.

Every business area is at 98-100%: Lending & Credit 100%, Payments 100%, Investment Management 100%, Client Management 100%, Channels 100%, Operations 100%, Compliance 100%, Trading & Back Office 99.9%, Business Support 99.9%, Technology 99.9%, Treasury & Risk 98.2%.

Full record, per-category table and limits: `avq_v4/KB_COVERAGE_V4_FINAL.md`. **Read its "four times it was wrong" section before quoting any coverage figure** — earlier numbers in this repo used a circular denominator and are void.

## Three caveats that must travel with this package

1. **Nothing is estate-verified.** Every fact was read from vendor documentation — tier E1 at best. An agent citing v4 cites a documented claim, not a verified one.
2. **49 of 135 irreversible-task claims are agent inference**, not documentation. The `reversible_evidence` column in `tasks_catalogue_MASTER.tsv` marks them `E4-inferred`. Verify before gating anything on them. Later waves tag inferences inline as `(inference)`; earlier waves do not.
3. **~200 documentation contradictions are recorded and unresolved on purpose** — duplicate task ids, parameters spelled two ways, sample code that declares one variable and uses another, worked examples whose arithmetic does not reconcile. An agent that hits one surfaces the conflict; it does not pick a side.
4. **PDF documentation (1,805 pages) was never opened.** If an answer lives only in a PDF, this KB does not have it.
5. **Long pages were sampled, not exhausted** — pages over ~4.5k characters were read in slices and some tails skipped; each affected row says so.

## Scrub

Vendor references → `EV4-nnnnn`. Firm, bank and person tokens removed by deterministic rules. User paths → `$HOME` / `$AVQ_ROOT`. Excluded entirely: vendor documentation copies and raw page text, binaries and images, the superseded 18-agent prompts, the interim coverage note. The id-to-reference map and the scrub log stay local and do not travel.

The final sweep looks for a fixed list of firm, bank, person, reviewer, squad, handle and host tokens, plus any email address. **The list itself is not reproduced here.** A scrub note that prints the names it removes publishes them in the act of hiding them — this file did exactly that until 2026-12-05. The tokens live in `scripts/scrub_tokens.local.txt`, which is local-only and never packaged; `stack_pack_v4.py` **refuses to build without it** rather than silently producing an unscrubbed package. The sweep's result is what belongs in a README, and it is: **0 residual hits across all 8 parts.**
`EV4-` ids are a separate numbering space from v3's `EV-` ids. Never resolve one against the other's map.

One scrub rule deserves note. A **client namespace prefix** appears in the vendor documentation in the shape `<ns>$<source>` — a technical identifier that happens to collide with the reference bank's token. The generic firm rule would have turned it into prose and corrupted a fact an agent needs, so a preceding rule maps the prefix to `clientns$`, keeping the `ns$source` shape intact. Verified in this build: **0 occurrences of the raw prefix in the shipped parts, 5 of `clientns$`.**

## Scripts (`scripts/`, Python 3.8+, stdlib only)

- `inventory_v4.py` — walks the tree, classifies every file, writes `INVENTORY_v4.tsv`.
- `stack_pack_v4.py` — scrubs and packs; refuses to write stacks if any sensitive token survives.
- `unstack_v4.py` — `list` / `verify` / `extract`; checks every file's byte count and sha256. Never executes anything.
