# Changelog

## 2026-12-25

- Reviewed and added three submitted tools from issues #10, #11, and #12: MySpinWheel Random Team Generator (3.1), Roll and Pick Team Picker (2.9), and SpinTheWheel.date Random Team Generator (2.5).
- Verified splitting behavior, attendance exclusions, CSV/copy/print exports, interactive wheel picking on MySpinWheel, opt-in analytics on Roll and Pick, and undisclosed third-party analytics/session-replay trackers on SpinTheWheel.date.
- Updated the 514-tool catalog, rankings, CSV, interaction evidence, and GitHub Pages explorer. [Review of issues #10–#12](./docs/ISSUE_REVIEWS_2026-12-25.md)

## 2026-12-03

- Re-reviewed Balanced Group Maker for issue #9 and raised it from 4.0 to 4.3. Verified pasted rosters, browser-side name substitution, sequential rotations, manual editing, and local exports. [Updated review](./docs/BALANCED_GROUP_MAKER_REVIEW_2026-12-03.md)

## 2026-12-02

- Re-reviewed Uniform Group Creator and raised its overall score from 4.3 to 4.4. The rotation benchmark records successful zero-repeat cases and repeats produced with the strict per-round setting enabled. [Updated review](./docs/UNIFORM_GROUP_CREATOR_REVIEW_2026-12-02.md)
- Added Balanced Group Maker at 4.0 after testing numeric and categorical balancing, pair constraints, custom size bounds, contradiction handling, and Excel export.
- Raised BeGoodTool Smart Grouping Tool from 3.0 to 3.5 after verifying the fix for uneven groups. Documented its best-effort handling of conflicting rules and rechecked drag-and-drop and Excel export.
- Updated the 511-tool catalog, rankings, CSV, interaction evidence, and GitHub Pages explorer. [Review of issues #7 and #8](./docs/ISSUE_REVIEWS_2026-12-02.md)

## 2026-10-08

- Added Uniform Group Creator from issue #6 after live tests of numeric/category balancing, together/apart rules, fixed placement, strict category separation, manual editing, CSV import, CSV/Excel/PDF exports, and a JSON backup round trip.
- Rated it 4.3 overall and documented discrepancies between its privacy policy, observed analytics requests, and the tested local import workflow.
- Updated the 507-tool catalog, CSV, rankings, shortlists, interaction evidence, and generated website.

## 2026-09-25

- Verified GroupMixer's live staged reveal and two design profiles in the current browser workflow; corrected both feature flags to `yes` and clarified how visual customization and weighted random entries are scored.

## 2026-09-23

- Reviewed all 503 tools for progressive group reveal, interactive assignment, and manual editing after generation; added per-tool evidence, CSV columns, and website filters and presets.
- Corrected SpinOfLuck Team Picker's stale wheel description and directly contradicted feature flags after checking its current generator; ratings remain unchanged pending a full rerating.
- Clarified that feature support is rated at the level a free account can reach, with signup requirements scored under account friction, matching how account-only tools such as Social Golfer Online were already rated.
- Marked GroupMixer's partial attendance and per-session capacities as `yes`: both work in full with a verified free account, and the account gate stays reflected in its account-friction score, pricing and cons.

## 2026-09-22

- Added TeamCreator, Visimon Breakout Room Generator Lite, Random Wheel Tools Multi-Round Group Generator, and TeamShuffler after live workflow reviews.
- Retired the unavailable 1000tools Random Pairs Generator and LessonKind Group Maker; recorded Chooseday's failing workflow as out of scope.
- Rechecked pricing, access, constraints, and exports across the update queue; corrected verified feature flags and category ratings without changing existing overall scores.
- Added HTTP and rendered-page snapshot manifests, a repeatable site-change check, and the review evidence report.
- Preserved the August UTEKAR retest and its lower ranking while updating the generated catalog and site.
- Benchmarked TeamCreator's live browser rotation against GroupMixer and its own Python reference; corrected TeamCreator's feature support and reduced its overall score from 4.3 to 3.2.

## 2026-08-01

- Retested UTEKAR Random Team Generator in a live browser and inspected its served frontend implementation.
- Corrected its review after reproducible tests showed deterministic team membership, ineffective repeat-pairing reduction, and multi-round results available only through CSV/JSON export.
- Updated its score, feature support, ranking, review evidence, CSV row, README listing, and generated site card.
- Regenerated derived data views, correcting a pre-existing GroupMixer CSV rating mismatch with the canonical JSON.

## 2026-06-03

- Expanded the ranked dataset from 256 to 501 reviewed tools across group generators, team pickers, classroom grouping tools, breakout-room planners, spreadsheet workarounds, AI workflows, and social-golfer schedulers.
- Added a reviewed-but-out-of-scope dataset with 103 evidence-tracked resources plus a schema, covering adjacent, unavailable, duplicate, app-store-only, documentation-only, and nonfunctional candidates.
- Updated the related commercial and sales-gated platform dataset to 58 entries.
- Refined review notes, ease-of-use assessments, ratings, and methodology details across newly added and previously reviewed tools.
- Updated generated JSON, CSV, README, and static GitHub Pages output for the expanded dataset.
- Added robots/sitemap updates and Cloudflare Web Analytics for search and visitor visibility.

## 2026-06-02

- Expanded the ranked dataset from 166 to 256 reviewed tools through additional discovered generator review batches.
- Added coverage for more team generators, randomizers, classroom/team builders, wheel-based pickers, and lightweight utility generators.
- Refreshed generated JSON, CSV, README, and static GitHub Pages output for the added reviews.

## 2026-06-01

- Added Google Search Console site verification.

## 2026-05-27

- Launched the public GitHub Pages explorer and initial review dataset with 166 reviewed tools.
- Added search, sorting, rating thresholds, quick filters, pricing filters, tag filters, feature filters, and filtered JSON copy.
- Added scoring methodology, contribution guide, issue templates, JSON data, CSV summary, and JSON schema.
- Added the related commercial and sales-gated platform dataset for adjacent event, networking, matchmaking, and scheduling platforms.
- Added prerendered static tool cards and a reusable card renderer to improve GitHub Pages SEO and no-JavaScript accessibility.
- Improved the explorer layout by moving sorting into the results header, reducing filter whitespace, and collapsing advanced filters.
- Cleaned, retested, corrected, and expanded review data across the initial discovery batches.
