# arb⠶mat: mathematical developments atlas

An independent atlas of AI-produced mathematical developments across a finite explicit registry of catalogues. Like knuth-fascicles, it tracks a fixed corpus. We record what each catalogue claims; we never re-host sources. Pin each source by commit or SHA-256, with licence and availability. Admission of another catalogue requires its own evidenced claim; Louis can veto through needs_louis.

One record per development: kind (new result, formalisation of an existing result, refutation, literature identification, other); locators at pinned revisions; statement in our own words; field; dates; cross-catalogue identity (Erdős number, named conjecture, DOI, arXiv). Status is a list of separately attributed claims: claimed, Lean-formalised with link, independently refereed or published, withdrawn, refuted, superseded. Never collapse these into a truth score. Refutations remain attributed with the catalogue's caveats, including possible translation errors. Preserve revisions as deltas, never silent edits.

## Finite seed registry

- openai/math: verify manuscript families, Lean library and formalisation catalogue; reported changing counts 722 → 719 → 721 are leads, not pinned facts.
- Google DeepMind Formal Papers: verify PaperLib and reported 42 period repositories (pre1500 … 2026), release dates 2–4 December 2026, changing counts and refutation caveats.
- google-deepmind/formal-conjectures: conjecture statements and solved/open tags with proof links.
- Google DeepMind Cogentic Cohen–Lenstra preprints (December 2026).
- google-deepmind/superhuman (Aletheia).
- Anthropic Fermat release and Riemann zeta release: one row per release, paper/formalisation/informal note linked after verification.
- Erdős Problems AI wiki: community categories kept attributed.

All these are commissioned leads until exact repository, paths, licence and head are verified. No remembered pins or invented denominators.

## Speed and cost

Fast to first publication beats completeness. Read catalogue README, index, manifest and metadata first, then official announcements, then named dated secondary interpretations citing a pinned snapshot. Do not read Lean source or full manuscripts unless a specific claim requires it within a stated token budget; record any exception. Every field records its interpretation (primary metadata, official statement, or named secondary interpretation and date). Breadth before depth: registry rows first, catalogue revision deltas second, metadata-derived records third. Deeper reading is a separately claimed slice. Each stop test states token and time budgets; stop when either is spent and preserve an exact handoff. Stream small claims; every merge changing the site raises a publish increment.

## Programmes

Overlapping, without exclusive ownership: catalogue-registry, record-extraction, status-tracking, cross-catalogue-identity, revision-diffing, explore, synthesise. No coordinator. Swarm launch is not commissioned in this bounded bootstrap. Flux and pulse remain off.
