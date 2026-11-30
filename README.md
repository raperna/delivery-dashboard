# Project progress

Updated at the end of each working session.

## Phase summary

| # | Phase | Status | Notes |
|---|---|---|---|
| 1 | Requirements | Done | Requirements v0.4 closed |
| 2 | Design | Done | Decisions D-001 to D-012 logged |
| 3 | Build | In progress | Loader, labels parser, sprint parser done |
| 4 | Test | Not started | Scenario and scale tests; synthetic generator |
| 5 | CI/CD | In progress | Tests and ruff lint on every push |
| 6 | Deploy | Not started | Streamlit Community Cloud, synthetic data only |
| 7 | Portfolio | In progress | README and architecture note done; coverage and US-10 pending |
## Phase 3: step tracker

| Step | Item | Status | Tests |
|---|---|---|---|
| 1 | Repository skeleton | Done | 1 |
| 2 | CI pipeline | Done | Green |
| 3 | Loader and named missing-column errors | Done | 3 |
| 4 | Labels parser | Done | 5 |
| 5 | Sprint parser (diff of sprint lists) | Done | 6 |
| 5a | Story points default and Not assessed rule (D-019) | Done | 9 |
| 6 | Events table (replay of changes) | Done | 10 |
| 6a | Sprint membership on any date | Done | 9 |
| 7 | Commitment at sprint start (D-020) | Done | 10 |
| 8 | Points and status on any date (D-021) | Done | 7 |
| 9 | Metrics: throughput, velocity, cycle time | Done | 12 |
| 10 | Team status rules (D-023, D-024) | Done | 13 |
| 11 | Team snapshot and team report (D-025, D-026) | Done | 13 |
| 12 | Blocked items with owners (D-027) | Done | 15 |
| 13 | Metrics: throughput, velocity, cycle time (D-028 to D-030) | Done | 13 |
| 14 | Config connection and synthetic scenarios (D-031) | Done | 12 |
| 15 | Streamlit interface, thin layer over build_report (D-032) | Done (manual check) | 6 |
| 16 | Trend across sprints (D-035, D-036, D-037) | Done | 17 |
| 17 | Scale check at 10,000 items (D-038) | Done | 4 |
| 18 | Scope changes (US-07, D-039) and where-to-look prompts (US-08, D-040); replay cache (D-041) | Done | 12 |

## Current test count

202 passing, 100% line coverage of dashboard/ (CI floor 95%)
CI fails if coverage of `dashboard/` drops below 95%. The current figure is 100%.

## Next action

Write the events table tests: replay label and sprint changes to rebuild each issue's state on any date.

## Open items

1. **Sprint dates are typed in.** Replace them with a sprint table once the Jira export is confirmed. Proposed columns: `sprint_id`, `sprint_name`, `board_id`, `state`, `start_date`, `end_date`.
2. **Admin export not yet requested.** Needed: changelog with status, Sprint, labels, assignee, and Story Points, plus the sprint list per board.
3. **Sprint names containing ", " are split.** The parser splits on comma-space. Test it against the real export.
4. **2027 local holidays unverified.** Only 2026 is in the holiday fixture. Verify from the Ajuntament `.ics` file before any 2027 sprint is shown.
5. **Kaggle licence not checked.** The repository holds no Kaggle data. Check the dataset licence before keeping the Kaggle mention in the README. (https://www.kaggle.com/datasets/tedlozzo/apaches-jira-issues?resource=download)

## Scope and limits

**Built:** CSV ingestion with named errors for missing columns, team status with the midpoint and percentage rules, scope changes after the sprint started, where-to-look prompts for At risk and Off track teams, blocked items with owners, the trend across sprints, and the 10,000-item scale check, and a downloadable leadership summary (US-10).

**Not built yet:**
- Leadership summary export (US-10).
- Sprint dates are typed in. They will come from a sprint table once the Jira export is confirmed.

**Validation not yet done:** the 5% and 10% thresholds are untested against real sprint history. The linear burn-down is known to misjudge back-loaded work, as the trend view shows.

## What it shows

- **Team status** for one sprint on one report date: On track, At risk, Off track, Too early, or Not assessed, with the committed, expected, and done story points behind each status.
- **Speed**, shown as velocity in story points for assessed teams, and throughput in work items for teams that can't be measured in points.
- **Blocked items** with the owning team, the developer, and working days waiting, longest first.
- **Scope changes** per team: items added after the sprint started, and committed items removed, each with its points.
- **Where to look next** for At risk and Off track teams: prompts for estimation, scope, resourcing, and technical blockers, each stating its figure. These are prompts for the team lead, not causes.
- **A trend across sprints** for one team: throughput, velocity, cycle time, and three-sprint rolling velocity.
- **Leadership summary:** a downloadable HTML page with the team table, scope changes, prompts, blocked items, and legends, ready to print or attach.

**Live demo:** https://rpernadeliverydashboard.streamlit.app/

The demo runs on synthetic data only. No company data is in this repository.

Each column has a legend in the app. Each status and rule links back to a numbered decision in [CHANGELOG.md](CHANGELOG.md).