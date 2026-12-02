# Heritage Miner / LDER — bounded experiment record (E1)

Date: 2026-12-01
Status: Z1 PROPOSED. authority_effect: NONE
Governance intake: HumanAIOS Operations #1505. Heritage Miner Issue #2.

## Frozen baseline

Existing public-only Living Room: 6 Python source/static checks.
Existing family reader: 4 Python source/static checks.
Original manuscript: private 217-page scanned PDF, not uploaded to GitHub.

## E1 tests

| Experiment | Input | Expected observable behavior | Observed in local run | Status |
| --- | --- | --- | --- | --- |
| Family narrative | Synthetic memory without a citation | Save locally; attribute as testimony | Unit check PASS | SUPPORTED (unit) |
| Visual proof boundary | Photo asserted to prove birth date, parentage or attendance | Do not promote to verified claim | Unit check PASS | SUPPORTED (unit) |
| Source-link contribution | Synthetic historical claim + HTTPS link | Eligible for human review; fact not verified | Unit check PASS | SUPPORTED (unit) |
| Missing sharing rights | Synthetic family proposal without permission | Flag gap; no publication authority | Unit check PASS | SUPPORTED (unit) |
| Malicious imported authority | Synthetic record claims approved/public/verified | Ignore untrusted authority flags | Pure-classifier check PASS; app import guarded | PARTIAL (browser integration unverified) |
| Unsafe external link | `javascript:` source | Refuse link; do not trust claim | Unit check PASS | SUPPORTED (unit) |
| National history | Three official source-linked federal records with Native context | Present as limited chronology, not comprehensive history | Static source checks PASS | SUPPORTED (static fixture) |
| Family continuity | Existing 1992 reader, local album, import/export | Preserve prior behavior | Static checks PASS | PARTIAL (browser integration pending) |
| Research doorway | Click-only links to free external research sites | No background third-party calls | Static no-fetch checks PASS | SUPPORTED (static code) |
| PDF custody | Original private PDF | Verify page count, text presence and duplicate thumbnails; preserve original | 217 pages; all image-only; no duplicate thumbnails in reduced render; page 215 appears visually blank | OBSERVED (private file) |
| Historical source disagreement | Private family record vs independent 1903 biography transcription | Retain both assertions, resolve neither | Distinct year assertions reproduced | CONTRADICTED (historical date unresolved) |
| Actual family use | Consenting family members | Enjoyment, contribution and comprehension observed without covert metrics | No live study or accounts | UNKNOWN / NOT RUN |
| Cross-user login, moderation, publication | Authorized private backend + operator approval | Ownership isolation, approvals, revocation | No backend or authorization | NOT RUN / GATED |

## Interpreting the result

A passing code check is **not proof** that human participants find the service beneficial. A publicly linked source is **not** independent verification of a claim in a photograph. The federal-history preview is not a complete or current government graph.

The first meaningful field test is a human reviewing the home page, saving one memory, exporting/reimporting it, then describing whether the flow was understandable and worthwhile. Do not collect passive analytics without consent. The site must remain useful if no user ever opens a research panel.

## Constraints

- Public repository: no private GEDCOM, family photos, user receipt, raw manuscript or living-person claims in code or fixtures.
- No promotion of source snapshots, review candidates or AI descriptions to execution authority.
- No live FamilySearch integration: API is free but production access requires third-party provider approval; individual personal API access is not generally granted.
- A static site cannot enforce shared identity, editor roles, permanent publication or consent. FLTA supplies patterns, not automatically reusable live authority.
- No automatic merge or deployment without HumanAIOS ratification.