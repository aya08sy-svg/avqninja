> **REFERENCE — not an entry point.** You do not paste this file.
>
> Read by: **INSTALL_START_HERE.md phase P2**. It says what v4 replaces, supersedes, adds and leaves alone.
>
> **The only file you paste is `INSTALL_START_HERE.md`** in the distribution
> folder. Nine files in this tree once began "paste this as the first message";
> eight of them were wrong, and this is one of the eight.

# MERGE_PLAN_V4 — what v4 replaces, supersedes, and leaves alone

Read before phase T3/T4 of `INSTALL_START_HERE.md`. v3's merge plan was a card-by-card overlap verdict because v3 was research. v4 is mostly doctrine, so this plan is organised by **what happens to what is already installed**.

## A. REPLACES — the installed thing stops being authoritative

| v4 file | Replaces | Why, and what to check first |
|---|---|---|
| `ROSTER_V4.md` + `agents_v4/` (11 prompts) | v2's 18 agent prompts | The 18 were inherited, not derived from the documentation. The recut is evidenced per agent in `ROSTER_V4.md`; `DECISION_RECORD_V4.md` records each merge and retirement. **Names changed too** — `NAME MAP` in `ROSTER_V4.md` maps old to new. Nothing is lost silently: a retired agent's duties are listed against the agent that absorbed them. A cutover is a behaviour change, so it is a separate decision (T3), not part of filing. |
| `config/claude_settings.deny.json` | whatever deny-list is live | 404 patterns: credential and token reads (`.env` and variants), plus destructive shapes on connected MCP tools. **Its effect is unverified** — the schema is recalled, not tested. Run the T5 canaries before trusting it. |
| `config/CLAUDE.md.bank-template` | nothing automatically | A **template**, not a drop-in. Diff it against the installed CLAUDE.md and keep whatever the installation already relies on. The 3,722-byte earlier draft is deliberately not shipped. |
| `KB_COVERAGE_V4_FINAL.md` | all earlier coverage claims, v3's included | Earlier figures used the crawl's own footprint as the denominator, which is circular. This one uses the vendor's 22,307-node TOC census. Any percentage quoted from an earlier document is wrong and should not be repeated. |

## B. SUPERSEDES WITHIN v4 — already excluded from this package, listed so nobody looks for them

- `KB_COVERAGE_V4.md` (the interim note) — excluded; `KB_COVERAGE_V4_FINAL.md` is the record.
- `agents_v4/_retired/` (the 18 old prompts) — excluded. If a cutover needs to be reversed, restore them from the v2 package, not from here.
- `config/CLAUDE.md.bank-template.superseded` — excluded.

`INVENTORY_v4.tsv` marks all of these `EXCLUDE_SUPERSEDED`, so the exclusion is auditable rather than invisible.

## C. ADDS — genuinely new, nothing to reconcile

| v4 content | What it is |
|---|---|
| `kb_expansion/tasks_catalogue_MASTER.tsv` | 1,295 rows, 810 distinct task ids, 14 columns: id, name, url, area, purpose, parameters, prerequisites, run mode, batch position, effect, reversibility, traps, lane, reversibility evidence tier. |
| `kb_expansion/lane_*/rules_candidates.tsv` | **8,788 rule candidates**, each with a stated check an agent can run. The single highest-value artefact in the package. |
| `kb_expansion/lane_*/harvest.tsv` | 10,589 structured rows across 7 sweep waves (RULE 4,124 / FACT 4,473 / ORIENT 712 / EMPTY 1,280): value, url, area, subject, substance, names, traps. |
| `kb_expansion/lane_*/procedures.md` | 1,840 procedure entries, each Goal / Prerequisites / Steps / Verification / Traps. |
| `kb_expansion/lane_W2_*/reference.tsv` | 2,037 reference rows — code tables, base parameters, rule loaders, DDICs, PL/SQL APIs — with an `activation` column saying what makes each one actually take effect. |
| `kb_expansion/lane_*/troubleshooting_matrix.tsv` | 104 rows of symptom / cause / fix kept as separate fields, so an agent can match on a symptom alone. |
| `kb_expansion/lane_*/` | 5,055 early-wave facts, 157 method cards, 475 worked-example notes, and the page provenance for all of it. |
| `TOOL_SAFETY_POLICY_V4.md` | TS-1..TS-25 and DE-01..DE-59: the no-delete guardrail, including the 59 catalogued ways a non-delete call destroys data anyway. |
| `ANCHOR_PROTOCOL_V4.md` | the grounding spec — 23 domains, 22 object classes, 9 triggers, 8 BP layers, conflict register CR-01..CR-23. Answers "a select without a where clause" by requiring two pins including an object class. |
| `RETRIEVAL_V4.md` + `kb_index/` | the retrieval index (13,384 units) that makes "load on demand" executable rather than aspirational. |
| `mvp/` | a 5-agent day-one subset, ~1,450 always-loaded tokens. Use this if the full roster is too big a first step. |
| `scenarios/`, `reference/`, `quickref/`, `templates/`, `checklists/`, `evaluation/`, `case_studies/`, `onboarding/` | 230 scenario files, 19 reference docs, 14 quickrefs, 12 templates, 10 checklists, 82 golden evaluation tasks, 12 case studies, 4 onboarding docs. |
| `tools/checks/` | 15 executable check scripts (S-01..S-19) with 154+ passing fixtures. **6 of 17 remain specification-only** (S-06, S-07, S-08, S-11, S-13, S-17) — they describe a check nobody has implemented. Treat them as a backlog, not as coverage. |

## D. LEAVES ALONE — v4 says nothing about these

- v1 (`avq_unstacked/`) and v2's restored KB tree: untouched. v4 adds a layer; it does not re-stack what came before.
- v3's research tree (`unstacked_v3_nov16/`): untouched and still cited. The one exception is the coverage figures in §A.
- `config/bank.toml` and anything else installation-specific: v4 ships no replacement.

## E. Conflicts to settle before or during merge

1. **Evidence id namespaces do not line up.** v3 uses `EV-nnnnn`, v4 uses `EV4-nnnnn`, and the numbering is independent — `EV-00001` and `EV4-00001` are different pages. If the two trees merge into one citation space, keep the prefixes distinct and never resolve one against the other's map.
2. **The roster cutover needs an owner.** Running 11 new agents beside 18 old ones under similar duties invites a developer picking the wrong one. Either cut over or trial under clearly distinct names — do not leave both live and unlabelled.
3. **49 inferred irreversibility claims need verification** before anything gates on them. They are tagged `E4-inferred` in the catalogue; a run in this estate is what promotes them.
4. **6 specification-only check scripts** need either an implementation or an explicit "not implemented" status, so nobody assumes a green run covered them.
   The sweep's own findings are the best source of new checks: 8,788 rule candidates each carry a
   stated check, and the recurring mechanisms (loader task required, `do_ovr_*` gate, default-off
   flag, generate-order flag) are each worth one script rather than one-off checks.
5. **Estate-specific deny paths are `UNKNOWN`** in the deny-list: the Installator config folder, the EPM alias, the JWT keystore, the wallet/`TNS_ADMIN` location, and the Atlassian token path. Someone with estate knowledge must fill these in, or those paths stay readable.

## F. What not to do

- Do not quote any coverage percentage from a pre-v4 document, **or from an earlier version of v4's own
  coverage note**. The figure was wrong four times before this one, always too flattering; the
  "four times it was wrong" section of `KB_COVERAGE_V4_FINAL.md` records each error and its cause.
- Do not present a v4 fact as verified. Everything is E1 at best — read from documentation, not run here.
- Do not resolve a recorded documentation contradiction by picking the more plausible side. Roughly 60 are recorded deliberately so an agent surfaces the conflict instead of guessing.
- Do not treat the 2,905 unread pages as a gap to close: 1,805 are PDF landing pages the sweep was
  barred from opening and 999 are one-line glossary stubs. Everything readable is at 99.9%.
- Do not assume a page type is low value. Five forecasts that a tier would be thin were all wrong;
  measured across 10,589 harvested pages, 81.2% carried a checkable rule or a concrete fact.
