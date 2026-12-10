# Fermat release metadata slice

## Frozen rule — 2026-12-10

Claim: `pin-anthropic-fermat`. Budget: 12,000 tokens and 25 minutes from acquisition at 15:12:58 UTC. Read repository identity, root tree, README, index and licence metadata only; no Lean source or manuscript bodies. Publish one registry row and at most one own-word development record if primary metadata identifies the development and attributed status. Counts require a named unit at the pinned revision. Unknown dates, licences, mathematical truth and independent acceptance remain explicit. No checked standing. Stop on exhausted budget or unavailable access and preserve evidence and next action.

## Findings and verdict

Observed repository: https://github.com/anthropics/fermats-last-theorem, default branch `main`, revision `6e837e75355538c7f80bab5b956861e86c4eacc2`; snapshot committer date `2026-09-24T14:06:36Z`. API repository identity, commit and root contents were read on 2026-12-10. The root LICENSE heading identifies Apache 2.0; README qualifies bundled web assets as separately licensed. Those assets were not individually reviewed. Release and development dates remain unknown: a commit timestamp is not a release date.

Read ranges: full README and formalization.yaml; first six LICENSE lines; root tree metadata. No Lean file or manuscript body was opened. README's embedded statement is metadata, not a separate source-file read. The YAML lists one formalisation project and two main-result declarations for the same theorem, not two mathematical developments. It classifies the project as math.NT / MSC2020 11D41, labels review self-assessed, and lists no reviewers. It names adaptations of existing mathematical arguments and upstream formalisation projects. Reported Lean, comparator and patched nanoda checks remain attributed reports; none was rerun. The metadata does not establish independent refereeing.

Exact evidence: [README](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/README.md), [formalization.yaml](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/formalization.yaml), [LICENSE](https://github.com/anthropics/fermats-last-theorem/blob/6e837e75355538c7f80bab5b956861e86c4eacc2/LICENSE). Root blob IDs: README `b2a839c8674977b3a8fa18fa1004da12af5277ec`, formalization.yaml `ff3bc7da09c86cb2c16b931774369668d57dd91e`, LICENSE `6f101c9faa913e222f966b68c5ce9890fe50344f`.

Verdict: one pinned registry row and one own-word formalisation record are supported by primary metadata. No checked standing, source transcription, inferred release date or global completeness count. Publication increment advances from 3 to 4. Public delivery will be verified after integration; an inaccessible public URL will be handed off precisely rather than reported as verified.
