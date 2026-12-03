# Living Room — LDER E0 preview

This is an **additive, public-only** preview for the existing family publication. Open `index.html` from a local web server to see the new foyer. The family story remains `../index.html` and is not edited.

## Implementation boundary

- LDER is a user-facing **host**. The prototype currently uses **four deterministic replies**, no model calls or autonomous agent.
- No login, accounts, public write API, analytics, family tree upload, public contribution, full historical graph, or government-source synchronization exists in this E0 preview. UI elements for unbuilt features are plainly labeled not enabled.
- Three specific historical source documents/collections are linked. This is an illustrative source-linked **fixture**, not a complete or authoritative federal history.
- Decorative historical-document graphics are **not** original images. Later editions can use licensed/rights-reviewed document scans with explicit captions and source-page links.
- Native history predates federal history. U.S. federal documents alone are insufficient to reproduce Native nations' histories; add tribally authored records and perspectives only after proper review.
- The family reader and its local contributions are unchanged. No family data is in the public fixture.

## Data model for the North Star

`data/public-history-fixture.json` keeps source identity, observation, dates, assertion status, and non-causal chronology. No unstated parent/child, causation, legal entitlement, or currentness can be inferred from chronology edges. This is intended to map onto existing HumanAIOS evidence records, not replace them.

## Test

```bash
python -m unittest discover -s site/living-room -p 'test*.py' -v
node --check site/living-room/living-room.js
```

## Human evaluation

Read the homepage on a phone; select all LDER prompts; open each original archive; then click the family reader. Outcome: can one person identify what is a documented record, what is an interpretation, and what is not yet available—without needing to understand HumanAIOS?

**No release, production deployment, change to existing family site, real-account setup, or Z2 admission is requested by this prototype alone.**

## Witness card gallery E2 (2026-12-02)

The National Story section now contains twelve selective, **source-linked historical cards**, listed chronologically. Cards distinguish founding declarations, domestic statutes, treaties with Native nations or foreign governments, and an authorization for military force (which is **not a treaty**). Each card includes:

- An **original, AI-generated illustration**, specifically labeled as *illustrative—not a historical photograph, facsimile, or primary source*. Twelve compact local WebP files are shipped with the source. Artwork is not evidence.
- A historical date, instrument type, represented parties, short description, an expandable **Many witnesses** panel with source links, an additional perspective, and an explicit coverage limit.
- Optional topic filters that require no account and never transmit a browsing event. All entries remain visible if JavaScript is disabled. Readers can still visit the original family book.

The structured source-bound snapshot is `data/history-cards-e2.json`. The previous three-record E0 fixture remains untouched. The gallery deliberately does not claim completeness or automatically sync current treaty status. Source links come from the National Archives, State Department, Cherokee Nation, Smithsonian, NATO, GovInfo, Library of Congress, and other named repositories. Some links point to official historical interpretations rather than original treaty pages, which are clearly distinguished by labels.

Run `python3 -m unittest discover -s site/living-room -p 'test*.py' -v` and `node --check site/living-room/living-room.js`. Test the HTML with a regular browser. No login, external image hosts, source scraping, publication, private-data upload, real-time federal synchronization, or family-network measurements were added.

### Reproducing the published cards

Run `python3 site/living-room/tools/render_cards.py` from any working directory after reviewing changes to the E2 JSON fixture. Use `--check` in CI to detect stale HTML: narrative copy, link destination, parties, and evidence limits must not silently diverge. The image assets are retained and labeled modern illustrations; this generator does not synthesize artwork or claim they are scanned originals.

## E3: American Indian treaty collection — additive preview

Twelve more documentary cards appear **after** the original E2 set. They use the `data/treaty-cards-e3.json` source record, separate from the E2 and original E0 fixtures. Each card links to an archival treaty or Smithsonian research entry and an additional interpretive perspective. U.S. treaties and Native nations' independent histories are not interchangeable; government catalog sources do not prove unanimous consent or later compliance.

Each card has an **artistic, generated background** cropped from a symbolic illustration sheet. These are not period photographs, accurate cultural reconstructions, or images of the actual treaties; any tribal objects in art are thematic and not identified as historical artifacts. They **must never be cited as documentary evidence**.

Crucial counterexample: the **1851 Horse Creek / Fort Laramie Treaty was signed but never ratified**, per the U.S. National Park Service. It is not silently promoted as ratified.

No event card establishes personal descent, tribal citizenship, land ownership or eligibility. Family links, when built, must be separate voluntary, source-supported relationships.

Run `python3 tools/render_treaties.py --check` and `python3 -m unittest discover -s . -p 'test*.py' -v` from this directory. Both the existing family reader and all original art remain intact. No live account, invitations, automatic research indexing or global publication is enabled.
