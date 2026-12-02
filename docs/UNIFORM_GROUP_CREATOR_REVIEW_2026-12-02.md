# Uniform Group Creator review and rotation benchmark (2026-12-02)

Uniform Group Creator now supports multi-round scheduling, live reveal, a live draft, and 12 attributes per free custom project. Its overall score rises from **4.3 to 4.4**, placing it **third** in the catalog. The repeat benchmark showed strong results in two shapes and significant repeats in others, including a run with the strict per-round switch enabled. [Live tool and pricing](https://uniformgroupcreator.com/) · [October review](./UNIFORM_GROUP_CREATOR_REVIEW_2026-10-08.md)

| Overall | Ease | Design | Features | Outputs | Privacy | Account | Results |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4.4 | 3.8 | 4.1 | 4.7 | 4.4 | 3.6 | 4.9 | 4.2 |

## Repeat avoidance

We used the free Local Mode, with no attributes, rules, or absences. For each shape, we pasted synthetic IDs, generated the first optimized assignment, and added each subsequent round through the Multi-Round Scheduler's optimized action at its default settings. Three trials used ascending roster order. Two more used reversed and even-index-then-odd-index order. No user-controlled seed was used. We validated every round for exact group sizes and one assignment per participant, then counted each pair meeting after its first as one repeat. Four-round results are prefixes of the longer runs for the same shape. [Full schedules and pair counts](../data/benchmarks/uniform-group-creator-2026-12-02.json)

| People | Groups × size | Rounds | Simple lower bound | Uniform Group Creator, five trials | GroupMixer public API, September |
|---:|---:|---:|---:|---:|---:|
| 9 | 3 × 3 | 4 | 0 | 4–6 | 0 |
| 12 | 4 × 3 | 4 | 0 | 0 | 0 |
| 16 | 4 × 4 | 5 | 0 | 19–21 | 0 |
| 20 | 5 × 4 | 5 | 0 | 0 | 0 |
| 12 | 4 × 3 | 6 | 6 | 9 | 7 |
| 9 | 3 × 3 | 5 | 9 | 10–12 | — |

The lower bound subtracts all possible distinct pairs from the number of pair encounters, with a minimum of zero. It need not be attainable. September's GroupMixer results establish that zero is attainable for the four matched zero-bound cases. The final 12-person comparison uses GroupMixer's observed time-limited result. Uniform generated successive rounds against the existing history, while GroupMixer's September API calls planned all requested rounds together. The results describe those workflows. Browser click timings and a hosted API's solve budget are unsuitable for a runtime comparison. [September benchmark and full comparison](./REPEAT_AVOIDANCE_BENCHMARK_2026-09-22.md)

The per-round **Strict Zero-Repeat Enforcement** switch was visibly enabled before generating each of rounds 2–5 for nine people in trios. The tool still committed rounds with **2, 4, and 6 repeat encounters** in rounds 3, 4, and 5, respectively. It flagged the ceiling before round 5 and reported repeats in its results. The feature is marked partial because the tested setting did not enforce an encounter cap on the returned schedule.

A separate run used the dedicated **Speed Networking** action after the first round. It kept the first three rounds repeat-free, then committed **six repeats each** in rounds 4 and 5 while still displaying a strict one-meeting cap. The pair meeting matrix correctly reported 33 of 36 pairs met, 12 repeat encounters, and 12 cap violations. These tests establish mixed results for sequential scheduling and for the claimed strict cap.

## Balancing and workflow

- Repeated the October eight-person fixture with numeric and categorical balancing. Both groups contained four people, two Red and two Blue labels, and 22 skill points. Ava and Hugo stayed together, Ben and Cora stayed apart, and Ava was pinned to Group 1. The browser's natural-language rule field successfully created all three rules. The visualizer showed its constraint lock active.
- Generated a separate nine-person custom project with all 12 numeric attributes in Local Mode. The wizard also exposed per-round attendance and capacity controls, lockable groups, leader and facilitator controls, and hard and soft pair rules. This benchmark measured uniform sizes and the three hard rules above.
- In the live demos, group-by-group reveal advanced from zero to one of five revealed groups. A manual snake-draft pick placed a player in a team and updated its displayed statistics. The visualizer retains drag-and-drop and swap tools. The current help describes deliberate overrides that retain the rule and show a violation, superseding the October dialog's rule-removal wording.

## Pricing, exports, and privacy

The free plan advertises up to three active projects, 12 attributes, rotations, live reveal, live draft, CSV, plain text, clipboard, and watermarked PDF. The current free export screen explicitly labeled the PDF as watermarked. The advertised **US$29 one-time** upgrade adds unlimited projects, watermark removal, and styled Excel, Word, Google Workspace, and Zoom/Teams exports. The October Excel download succeeded on the earlier release. Current paid entitlements were checked from the product's pricing and help, without a purchase. [Pricing and help](https://uniformgroupcreator.com/)

The updated policy now discloses Google Analytics and says Local Mode file parsing runs in the browser. The tested paste and solve paths used a browser worker and showed no synthetic names in inspected request URLs or captured bodies. Google Analytics, DoubleClick, and Google audience requests were still observed, although the policy says it uses no advertising trackers. The policy describes separate optional data paths for cloud sync, Google integrations, the cloud solver API, and an opt-in Gemini rule parser. It also says share links carry display names in the URL fragment. Those integrations, share-link contents, and server retention are outside this review. [Privacy Policy in the site footer](https://uniformgroupcreator.com/)
