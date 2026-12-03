# Balanced Group Maker re-review (2026-12-03)

Balanced Group Maker rises from **4.0 to 4.3/5**, placing it **fourth** in the catalog. The free public web tool now accepts pasted rosters, plans sequential rounds, and lets organizers edit and export assignments. Testing used synthetic rosters without signing in. [Issue #9](https://github.com/guwidoe/awesome-group-generators/issues/9) · [Initial review](./ISSUE_REVIEWS_2026-12-02.md) · [Live tool](https://group-maker.kindoflost.com/)

| Overall | Ease | Design | Features | Outputs | Privacy | Account | Results |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4.3 | 4.1 | 3.9 | 4.4 | 4.5 | 3.4 | 5.0 | 4.4 |

## Roster input and privacy

The **Paste a table** tab accepted a one-column name roster and a semicolon-delimited CSV with a quoted label containing a semicolon. With no priority row in the pasted CSV, the form showed one priority selector per trait. The file picker accepts `.xlsx`. CSV input is available as pasted text, which the catalog marks as partial CSV import support.

In current Chrome, both pasted rows and a synthetic workbook went through the JSON solver path. The captured request and response contained `P1`, `P2`, and similar IDs in place of participant names. The solver still received trait names and values and the together/apart codes. An extra notes sheet in the uploaded workbook stayed out of the solver request and was included in the exported workbook. This protects the name column in the tested paths. A trait or rule code can still contain identifying information if the organizer enters it there.

The server still computes the groups. Google Analytics is disclosed and present on the page. The no-JavaScript form and older-browser workbook fallback can send the full workbook. The updated policy describes retention, which was outside the test. The Sheets add-on and MCP workflow were also outside this re-review. [Privacy policy](https://group-maker.kindoflost.com/privacy)

## Sequential rotations

The form offers up to ten rounds. Each round is planned against previous pairings. We checked that everyone appeared exactly once per round and independently counted repeats from all generated memberships. A repeat is one meeting of a pair after its first. [Synthetic inputs and full schedules](../data/review-evidence/balanced-group-maker-2026-12-03.json)

| Fixture | Shape | Repeats by round | Total |
|---|---|---|---:|
| Nine names with no traits | 3 groups of 3, 4 rounds | 0, 0, 0, 0 | 0 |
| Sixteen names with a label and numeric score | 4 groups of 4, 5 rounds | 0, 0, 0, 4, 4 | 8 |

The nine-person run covered all 36 possible pairs. A zero-repeat schedule exists for the 16-person shape without balancing attributes, as shown in the September benchmark. The current test also included two traits and used the tool's successive-round workflow. The tool minimizes and reports repeats, and the tested form offers no separate hard pair-meeting cap. [September benchmark](./REPEAT_AVOIDANCE_BENCHMARK_2026-09-22.md)

## Editing and outputs

The eight-person workbook initially produced two groups of four with both hard pair rules satisfied. Moving one member to the other group worked through the name menu and drag-and-drop. The edit changed the sizes to 3/5, showed the label balance score dropping from 100.0 to 75.0 and the numeric score from 100.0 to 56.2, and flagged the broken together rule. Undo restored the solved assignment. Manual edits can therefore produce an assignment that violates a hard rule even though the generated result honored it.

The updated groups appeared in the downloaded CSV and Excel workbook, clipboard text, and browser-printed PDF. The Excel file kept the input and notes tabs and included updated `groups` and `balance` tabs. A separate multi-round CSV contained one column per round and matched all four visible assignments. The catalog marks PDF support as partial because it uses the browser's print flow.
