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