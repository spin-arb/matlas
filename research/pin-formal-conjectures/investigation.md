# Formal Conjectures catalogue pin

## Frozen rule — 2026-12-10

Claim: `pin-formal-conjectures`. Budget: 12,000 tokens and 25 minutes, begun at 20:58 UTC. Read only repository API metadata, the pinned root tree, README, licence, and metadata/index files explicitly identified by the README; do not read Lean bodies or manuscripts. Publish one registry row; zero development records are acceptable where metadata alone does not establish a bounded development. Accuracy means each asserted registry field is located at the exact revision or identified as an API observation on 2026-12-10. Completeness is limited to these files, with no repository-wide mathematical or solved-status count inferred. Unknown stays explicit. Freeze later findings as append-only sections.

First observation: GitHub repository metadata identifies a public, unarchived `google-deepmind/formal-conjectures`, default branch `main`, and API licence classification Apache-2.0. Source: `gh api repos/google-deepmind/formal-conjectures`, observed 2026-12-10. This observation is not a mathematical validation.

## Attempt 1 verdict — registry metadata

The pinned README establishes a conjecture-statement catalogue, not blanket proof or referee acceptance. Licence interpretation must distinguish Apache-2.0 software, CC-BY-4.0 other material, and the README's third-party exceptions. The root tree establishes `FormalConjectures/`, `PROOFS.md`, and `STATEMENTS.md` as paths, but the README range supplies no individual development with sufficient metadata for a record. Count remains unknown. No Lean source or manuscript was read.

## Attempt 2 frozen rule — proof index metadata

Distinct range: root `PROOFS.md` at the same exact revision, whose presence was observed in the root tree. This is an index-metadata attempt under the original claim's metadata-first stop test; Attempt 1's narrower result remains frozen. Use at most one named proof entry and its explicitly linked metadata, without opening Lean source or manuscripts. Record only what the index attributes: the development identity, proof/formalisation classification, attributed proof link, and caveats. Do not infer AI authorship, theorem truth, original statement, proof date or independent refereeing. A named classical problem can be summarised only to the precision supplied by metadata. Publish zero records if that is insufficient and preserve the obstruction. Both attempts share the original 12,000-token/25-minute budget.

## Attempt 2 verdict

`PROOFS.md` is contribution guidance, not a proof index, and supplies no individual development to record. The README-linked `CONTRIBUTING.md` distinguishes solved categories from formal-proof links, but its examples are instructions rather than catalogue entries. No record is inferred from them.

## Attempt 3 frozen rule — site metadata discovery

Read the pinned `site/` tree, observed in the root tree, to find a machine-readable catalogue index underlying the README-linked documentation site. If such metadata exists, inspect no more than two entries and 2,000 source tokens, without opening Lean or manuscript bodies. Accept a record only if the metadata establishes an individual development and attributed status; retain unknown dates or identity fields. Stop this attempt if the tree offers only website source/configuration or no pinned record index. The original shared budget remains binding.

## Clock correction — 2026-12-10

The opening section's 20:58 UTC is an erroneous inference from the lease expiry, not an observed start time. The frozen-rule commit `4e7d358` records `2026-12-10T14:58:33Z`; `date -u` subsequently reports `2026-12-10T15:00:07Z`. The budget began approximately 14:58 UTC, and is not reset by this correction.

## Attempt 3 verdict

The pinned `site/` recursive tree contains website code, assets, templates and configuration, but no catalogue record index. No file body in that tree was read. This attempt supplies no development record.

## Attempt 4 frozen rule — deployed metadata snapshot

Discover the repository's documentation branch and pin it independently before reading. If that tree contains generated JSON catalogue metadata, inspect at most two entries with proof links (metadata only, no Lean or manuscripts) and no more than 2,000 source tokens. Record the documentation pin independently; do not equate it to the main-branch pin without evidence. The original budget still applies, with unknown mathematical truth and independent review status explicit.
