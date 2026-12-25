#!/usr/bin/env python3
"""Import a review-builder JSON draft into public awesome-list data files.

This script intentionally publishes a cleaned review dataset, not internal
review-builder state/history. It reads a source JSON draft and writes:

- data/tools.json
- data/tools.csv
- README.md
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = Path.cwd() / "review-builder-current.json"
RATING_KEYS = [
    "easeOfUse",
    "design",
    "features",
    "outputs",
    "privacy",
    "accountFriction",
    "resultQuality",
]
INTERACTION_FEATURES = [
    "Progressive group reveal",
    "Interactive assignment process",
    "Manual post-generation editing",
]
FEATURE_VALUES = {"yes", "partial", "no", "na"}

USE_CASE_SHORTLISTS = [
    (
        "Useful for serious group-generation jobs",
        ["GroupMixer", "ChatGPT Pro Extended Reasoning", "Social Golfer Online"],
        "For broad, real-world grouping problems, compare a purpose-built solver against AI-assisted custom workflows and niche schedulers.",
    ),
    (
        "Multi-round / repeat minimization",
        ["GroupMixer", "Social Golfer Online", "Good-Enough Golfers"],
        "These tools focus on repeated rounds and reducing duplicate pairings; some are broad planners while others are golf/social-golfer-specific.",
    ),
    (
        "Constraint-aware grouping",
        ["GroupMixer", "Uniform Group Creator", "Clever Groups"],
        "Compare multi-round constraints, browser-local attribute balancing with pair rules, and participant-preference matching.",
    ),
    (
        "Preference/self-entry matching",
        ["Clever Groups", "BuddyMatcher", "Educatarea Random Group Generator"],
        "These are credible alternatives when participant preference capture or classroom-specific setup matters more than repeat minimization.",
    ),
    (
        "Staged group reveal",
        ["GroupMixer", "Batch Group Generator", "Online Stopwatch Random Group Generator"],
        "These reveal generated assignments in stages for an audience; they differ in classroom polish, controls, and exports.",
    ),
    (
        "Interactive assignment",
        ["Picker Wheel Team Picker", "Draftastic", "PairForm"],
        "These let participants or organizers actively assign people through a wheel, draft, or self-join flow.",
    ),
    (
        "Adjust groups after generation",
        ["GroupMixer", "Uniform Group Creator", "Clever Groups"],
        "Use these when a generated draft needs organizer changes. Uniform Group Creator offers a constraint lock and conflict warnings.",
    ),
    (
        "Polished simple random splitters",
        ["Wooclap Team Picker", "Calcbe Team Generator", "Instructron Group Generator"],
        "Good choices when you only need quick one-off random groups and do not need a full planning workspace.",
    ),
    (
        "Mobile/native team generation",
        ["Team Shake", "ClassDojo Group Maker", "Classroomscreen Group Maker"],
        "Useful when the organizer is already in a classroom/mobile app workflow.",
    ),
    (
        "Privacy-friendly browser/local options",
        ["GroupMixer", "Good-Enough Golfers", "Calcbe Team Generator"],
        "These avoid the worst ad-tech/hosted-roster patterns among the reviewed tools.",
    ),
]


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "tool"


def lines(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    if not isinstance(value, str):
        return []
    return [line.strip(" -\t") for line in value.splitlines() if line.strip(" -\t")]


def public_feature(value: Any) -> str:
    if value is True:
        return "yes"
    if value is False:
        return "no"
    if value in FEATURE_VALUES:
        return str(value)
    # Public data should not contain unknowns. Missing/unknown values should be
    # resolved in the review-builder before export.
    raise ValueError(f"Unsupported feature value for public export: {value!r}")


def derive_tags(tool: dict[str, Any]) -> list[str]:
    features = tool.get("features", {})
    ratings = tool.get("ratings", {})
    tags: list[str] = []
    if features.get("Multiple rounds/sessions") == "yes" or features.get("Repeat encounter limits") == "yes" or features.get("Unique-contact optimization") == "yes":
        tags.append("multi-round")
    if any(features.get(key) in {"yes", "partial"} for key in [
        "Hard keep-together constraints",
        "Hard keep-apart constraints",
        "Attribute balance constraints",
        "Soft prefer-together constraints",
        "Soft prefer-apart constraints",
        "Pair meeting count targets",
    ]):
        tags.append("constraints")
    if features.get("Self-join participant link") == "yes":
        tags.append("self-join")
    if features.get("Runs in browser") == "yes" and ratings.get("privacy", 0) >= 4:
        tags.append("privacy-friendly")
    if features.get("Spreadsheet CSV export") == "yes" or ratings.get("outputs", 0) >= 4:
        tags.append("strong-exports")
    if ratings.get("features", 0) <= 1.8 and ratings.get("resultQuality", 0) <= 2.1:
        tags.append("basic-randomizer")
    if "ChatGPT" in tool.get("name", "") or "AI" in tool.get("summary", ""):
        tags.append("ai-assisted")
    return tags


def load_tools(source: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    raw = json.loads(source.read_text())
    state = raw["state"]
    tools = []
    seen_ids: set[str] = set()
    sorted_tools = sorted(
        state["tools"],
        key=lambda item: (-float(item["overallRating"]), item["name"].lower()),
    )
    for rank, item in enumerate(sorted_tools, start=1):
        ratings = item.get("ratings", {})
        missing = [key for key in RATING_KEYS if key not in ratings]
        if missing:
            raise ValueError(f"{item.get('name')} missing ratings: {missing}")
        features = {key: public_feature(value) for key, value in sorted(item.get("features", {}).items())}
        missing_interaction = [key for key in INTERACTION_FEATURES if key not in features]
        if missing_interaction:
            raise ValueError(
                f"{item.get('name')} missing reviewed interaction features: {missing_interaction}; "
                "reconcile the review-builder source before importing it"
            )
        tool_id = slugify(item["name"])
        if tool_id in seen_ids:
            suffix = 2
            while f"{tool_id}-{suffix}" in seen_ids:
                suffix += 1
            tool_id = f"{tool_id}-{suffix}"
        seen_ids.add(tool_id)
        public = {
            "id": tool_id,
            "rank": rank,
            "name": item["name"],
            "url": item.get("href") or item.get("url") or "",
            "bestFor": item.get("bestFor", ""),
            "summary": item.get("summary", ""),
            "pricing": item.get("pricing", ""),
            "overallRating": float(item["overallRating"]),
            "overallComment": item.get("overallComment", ""),
            "ratings": {key: float(ratings[key]) for key in RATING_KEYS},
            "ratingComments": {key: item.get("ratingComments", {}).get(key, "") for key in RATING_KEYS},
            "features": features,
            "pros": lines(item.get("pros")),
            "cons": lines(item.get("cons")),
            "reviewNote": item.get("notes", ""),
        }
        public["tags"] = derive_tags(public)
        tools.append(public)
    meta = {
        "title": "Awesome Group Generators",
        "description": "A transparent, curated review dataset for group generators, team pickers, classroom grouping tools, breakout-room planners, and social-golfer schedulers.",
        "sourceRevisionId": raw.get("revisionId"),
        "sourceSavedAt": raw.get("savedAt"),
        "exportedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "toolCount": len(tools),
        "ratingScale": "0.0 to 5.0 stars, higher is better",
        "ratingCategories": RATING_KEYS,
        "featureValues": sorted(FEATURE_VALUES),
    }
    return meta, tools


def write_json(meta: dict[str, Any], tools: list[dict[str, Any]]) -> None:
    payload = {"metadata": meta, "tools": tools}
    path = ROOT / "data" / "tools.json"
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def write_csv(tools: list[dict[str, Any]]) -> None:
    path = ROOT / "data" / "tools.csv"
    fieldnames = [
        "rank",
        "name",
        "url",
        "overallRating",
        *RATING_KEYS,
        *INTERACTION_FEATURES,
        "bestFor",
        "pricing",
        "tags",
    ]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for tool in tools:
            row = {
                "rank": tool["rank"],
                "name": tool["name"],
                "url": tool["url"],
                "overallRating": tool["overallRating"],
                **tool["ratings"],
                **{feature: tool["features"][feature] for feature in INTERACTION_FEATURES},
                "bestFor": tool["bestFor"],
                "pricing": tool["pricing"],
                "tags": ",".join(tool["tags"]),
            }
            writer.writerow(row)


def fmt_score(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


def md_link(label: str, url: str) -> str:
    if not url:
        return label
    return f"[{label}]({url})"


def table_rows(tools: list[dict[str, Any]], limit: int | None = None) -> str:
    rows = ["| Rank | Tool | Score | Useful for | Tags |", "|---:|---|---:|---|---|"]
    subset = tools if limit is None else tools[:limit]
    for tool in subset:
        tags = ", ".join(tool["tags"][:4]) or "—"
        rows.append(
            f"| {tool['rank']} | {md_link(tool['name'], tool['url'])} | {fmt_score(tool['overallRating'])} | {tool['bestFor']} | {tags} |"
        )
    return "\n".join(rows)


def shortlist_cell(tool: dict[str, Any] | None) -> str:
    if not tool:
        return "—"
    return f"{md_link(tool['name'], tool['url'])} ({fmt_score(tool['overallRating'])})"


def write_readme(meta: dict[str, Any], tools: list[dict[str, Any]]) -> None:
    by_name = {tool["name"]: tool for tool in tools}
    shortlist_rows = []
    for label, names, note in USE_CASE_SHORTLISTS:
        picked = [by_name.get(name) for name in names]
        shortlist_rows.append(
            f"| {label} | {shortlist_cell(picked[0])} | {shortlist_cell(picked[1])} | {shortlist_cell(picked[2])} | {note} |"
        )
    readme = f"""# Awesome Group Generators

A curated, transparent list of tools for generating groups, teams, classroom groups, workshop breakout rooms, speed-networking rotations, and social-golfer schedules.

This repository publishes a review dataset, scoring methodology, correction workflow, and GitHub Pages explorer so tool owners and users can point out stale data or unfair ratings. Ratings are editorial, evidence-based, and open to correction requests.

![A confused person overwhelmed by spreadsheets, browser windows, sticky notes, and group-generation chaos.](./assets/confused-group-generator-hero.png)

## Website

- Interactive explorer: https://guwidoe.github.io/awesome-group-generators/

## Data files

- [`data/tools.json`](./data/tools.json) — full structured dataset
- [`data/tools.csv`](./data/tools.csv) — spreadsheet-friendly summary
- [`data/tools.schema.json`](./data/tools.schema.json) — JSON schema
- [`data/related-commercial-platforms.json`](./data/related-commercial-platforms.json) — non-ranked related commercial/sales-gated platforms
- [`data/related-commercial-platforms.schema.json`](./data/related-commercial-platforms.schema.json) — schema for the non-ranked related-platform list
- [`data/reviewed-out-of-scope.json`](./data/reviewed-out-of-scope.json) — reviewed adjacent resources that were deliberately not ranked
- [`data/reviewed-out-of-scope.schema.json`](./data/reviewed-out-of-scope.schema.json) — schema for the reviewed out-of-scope list
- [`METHODOLOGY.md`](./METHODOLOGY.md) — scoring rubric and review rules
- [`docs/SITE_MONITORING.md`](./docs/SITE_MONITORING.md) — page-snapshot baseline and change-check workflow
- [`docs/UPDATE_PASS_2026-09-22.md`](./docs/UPDATE_PASS_2026-09-22.md) — September corrections and market intake
- [`docs/REPEAT_AVOIDANCE_BENCHMARK_2026-09-22.md`](./docs/REPEAT_AVOIDANCE_BENCHMARK_2026-09-22.md) — measured TeamCreator and GroupMixer repeat avoidance
- [`docs/INTERACTION_FEATURE_AUDIT_2026-09-23.md`](./docs/INTERACTION_FEATURE_AUDIT_2026-09-23.md) — live reveal, interactive assignment, and manual editing audit
- [`docs/MARKET_REVIEW_2026-10-01.md`](./docs/MARKET_REVIEW_2026-10-01.md) — live reviews of three new tools and the Clever Groups update
- [`docs/UNIFORM_GROUP_CREATOR_REVIEW_2026-10-08.md`](./docs/UNIFORM_GROUP_CREATOR_REVIEW_2026-10-08.md) — tested balancing, constraints, exports, and privacy discrepancies for issue #6
- [`data/review-evidence/uniform-group-creator-2026-10-08.json`](./data/review-evidence/uniform-group-creator-2026-10-08.json) — reproducible cases and results for that review
- [`docs/UNIFORM_GROUP_CREATOR_REVIEW_2026-12-02.md`](./docs/UNIFORM_GROUP_CREATOR_REVIEW_2026-12-02.md) — current review and repeat-avoidance comparison for Uniform Group Creator
- [`data/benchmarks/uniform-group-creator-2026-12-02.json`](./data/benchmarks/uniform-group-creator-2026-12-02.json) — full rotation schedules and independently counted repeats
- [`docs/MARKET_REVIEW_2026-11-03.md`](./docs/MARKET_REVIEW_2026-11-03.md) — November additions and Social Golfer corrections
- [`data/review-evidence/market-review-2026-11-03.json`](./data/review-evidence/market-review-2026-11-03.json) — live test cases and records for those updates
- [`docs/ISSUE_REVIEWS_2026-12-02.md`](./docs/ISSUE_REVIEWS_2026-12-02.md) — BeGoodTool regression retest and Balanced Group Maker review for issues #7 and #8
- [`data/review-evidence/issue-reviews-2026-12-02.json`](./data/review-evidence/issue-reviews-2026-12-02.json) — synthetic inputs, measured assignments, and export checks
- [`docs/BALANCED_GROUP_MAKER_REVIEW_2026-12-03.md`](./docs/BALANCED_GROUP_MAKER_REVIEW_2026-12-03.md) — pasted rosters, repeat avoidance, roster privacy, and editing for issue #9
- [`data/review-evidence/balanced-group-maker-2026-12-03.json`](./data/review-evidence/balanced-group-maker-2026-12-03.json) — synthetic schedules, request checks, and edited export evidence
- [`docs/ISSUE_REVIEWS_2026-12-25.md`](./docs/ISSUE_REVIEWS_2026-12-25.md) — live reviews of MySpinWheel, Roll and Pick, and SpinTheWheel.date for issues #10, #11, and #12
- [`data/review-evidence/issue-reviews-2026-12-25.json`](./data/review-evidence/issue-reviews-2026-12-25.json) — synthetic test cases, export checks, and network/privacy records for those reviews
- [`data/review-evidence/interaction-features-2026-09-23.json`](./data/review-evidence/interaction-features-2026-09-23.json) — per-tool support evidence for those three features

Current export: **{meta['toolCount']} tools**, base review-builder revision **{meta.get('sourceRevisionId')}**, exported **{meta['exportedAt']}**.

## Related and out-of-scope resources

Sales-gated event platforms, enterprise matchmaking suites, coffee-chat apps, and app-store-only products are not mixed into the ranked list unless a self-serve generator, open demo, or runnable implementation can be reviewed. We track those adjacent products separately in [`data/related-commercial-platforms.json`](./data/related-commercial-platforms.json) so the main rankings stay limited to verifiable tools.

We also keep a reviewed-but-out-of-scope record in [`data/reviewed-out-of-scope.json`](./data/reviewed-out-of-scope.json) for LMS-native documentation, research/model references, unavailable repos, duplicate/fork variants, and adjacent products that were checked but not ranked.

## Use-case shortlists

The shortlists below show three candidates per use case so readers can compare leading options instead of seeing only a single winner. Shortlist order reflects fit for that use case, not the global score alone.

| Use case | #1 | #2 | #3 | Notes |
|---|---|---|---|---|
{chr(10).join(shortlist_rows)}

## Top 20 reviewed tools

{table_rows(tools, limit=20)}

## All reviewed tools

{table_rows(tools)}

## How to challenge a rating

If a tool changed, a feature is missing, or a rating seems unfair, please open an issue:

- **Correction request** — factual changes, broken links, feature updates
- **Rating dispute** — explain which rating seems unfair and provide evidence
- **New tool suggestion** — propose a group generator that should be reviewed

Good reports include a URL, reproduction steps, screenshots if useful, and a short explanation of why the current data is wrong. Final ratings remain editorial, but well-supported corrections are welcome.

## Scope

Included tools may be:

- random group generators
- team pickers
- classroom group makers
- breakout-room assignment tools
- social-golfer / repeat-minimization schedulers
- spreadsheet or AI workarounds when people realistically use them for grouping

Tools that do not generate groups at all may be rejected or kept only as low-rated workaround entries. Sales-gated commercial platforms and adjacent event-networking products are tracked separately and are not star-rated unless a self-serve generator, open demo, or runnable implementation can be reviewed. Resources explicitly checked and rejected from the ranked dataset may also be recorded in the reviewed out-of-scope list.

## License

See [`LICENSE.md`](./LICENSE.md). In short: scripts are MIT licensed; review data and written content are published under CC BY 4.0.
"""
    (ROOT / "README.md").write_text(readme)


def main() -> None:
    import sys

    source = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_SOURCE
    if not source.exists():
        raise SystemExit(
            f"Source review-builder file not found: {source}\n"
            "Pass a source path, e.g. python3 scripts/import_review_builder_json.py ../path/to/current.json"
        )
    (ROOT / "data").mkdir(exist_ok=True)
    meta, tools = load_tools(source)
    write_json(meta, tools)
    write_csv(tools)
    write_readme(meta, tools)
    subprocess.run(["node", str(ROOT / "scripts" / "build_static_site.mjs")], check=True)
    print(f"Exported {len(tools)} tools from {source}")


if __name__ == "__main__":
    main()
