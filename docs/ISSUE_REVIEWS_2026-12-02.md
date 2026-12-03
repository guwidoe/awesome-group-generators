# BeGoodTool and Balanced Group Maker reviews (2026-12-02)

Both reviews used synthetic rosters and the free public workflows. The scores follow the [catalog methodology](../METHODOLOGY.md). Reproduction inputs and representative assignments are in the [structured evidence](../data/review-evidence/issue-reviews-2026-12-02.json).

| Tool | Overall | Ease | Design | Features | Outputs | Privacy | Account | Results |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BeGoodTool Smart Grouping Tool | 3.5 | 2.9 | 3.2 | 4.0 | 3.3 | 0.9 | 5.0 | 3.6 |
| Balanced Group Maker | 4.0 | 3.2 | 3.6 | 3.9 | 4.0 | 2.8 | 5.0 | 4.3 |

## BeGoodTool Smart Grouping Tool

The team reported fixing a reversed size penalty in November. With three groups, the default ±1 size tolerance, and no rules, the live tool split seven participants **3/2/2** and twelve participants **4/4/4** in two fresh runs per case. Every participant was assigned once. The historical **3/3/1** and **5/5/2** results are superseded in the current review. [Issue #7](https://github.com/guwidoe/awesome-group-generators/issues/7) · [Live tool](https://begoodtool.com/smart-grouping/en)

With eight participants, the tool produced **4/4** groups, keeping Ada and Bo together and Cy and Di apart, with zero reported violations. When Ada and Bo were required to be both together and apart, it still produced a draft and reported one hard violation. The interface says its search prioritizes hard rules and asks users to inspect violations and unassigned people. The catalog marks hard pair rules as partial for this best-effort behavior. The result-quality score rises from **2.4 to 3.6** and the overall score from **3.0 to 3.5**.

A separate six-person case confirmed that moving a member between groups changed the assignment and that the downloaded Excel workbook reflected the move. The workbook opened with `Groups`, `Rules`, and `Violations` sheets. Some column headers were in Chinese in the English workflow. Google ad and consent requests and Cloudflare analytics were observed. The synthetic names in the manual-edit case did not appear in the inspected request URLs or captured request bodies. The privacy score reflects the advertising footprint.

## Balanced Group Maker

This section records the initial release tested on December 2. See the [December 3 re-review](./BALANCED_GROUP_MAKER_REVIEW_2026-12-03.md) for the current features, privacy behavior, and score.

The standalone web form accepts a formatted `.xlsx` roster and takes a group count or a shared size range. Its documented mixed-integer solver balances categorical counts and numeric averages, with trait priorities and hard pair rules. The author’s 30-person sample produced six groups of five, kept the three linked students together, and placed all three students with the separation code into different groups. [Issue #8](https://github.com/guwidoe/awesome-group-generators/issues/8) · [Live tool](https://group-maker.kindoflost.com/)

An independent eight-person workbook produced two groups of four with **two A and two B labels each** and a **4.5 score average** in each group. Both pair rules held. A ten-person workbook with sizes limited to three or four yielded **4/3/3** groups. Contradictory pair rules returned an explicit error naming the conflict and produced no assignment. The downloaded workbook contained the original roster plus `groups` and `balance` tabs, and the balance figures agreed with the independently calculated results.

The required worksheet layout adds setup work. The web result arrives as a complete assignment and has no in-app member editing or multi-round planning. The Google Sheets Marketplace listing and MCP documentation were checked. The rating is based on the standalone web workflow, and the add-on and MCP solves were outside the live test. [Google Sheets listing](https://workspace.google.com/marketplace/app/balanced_group_maker/1024827901921) · [MCP documentation](https://group-maker.kindoflost.com/mcp-server)

The submitted workbook goes to the service for solving. The published policy says the service discards workbook contents after the request and records usage metrics. It also discloses Google Analytics. Retention was outside the scope of the live test. [Privacy policy](https://group-maker.kindoflost.com/privacy)
