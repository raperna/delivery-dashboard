# Project progress

Updated at the end of each working session.

## Phase summary

| # | Phase | Status | Notes |
|---|---|---|---|
| 1 | Requirements | Done | Requirements v0.4 closed |
| 2 | Design | Done | Decisions D-001 to D-012 logged |
| 3 | Build | Done | Loader, labels parser, sprint parser done |
| 4 | Test | Done | Scenario and scale tests; synthetic generator |
| 5 | CI/CD | Done | Tests and ruff lint on every push |
| 6 | Deploy | Done | Streamlit Community Cloud, synthetic data only |
| 7 | Portfolio | Done | README and architecture note done; coverage and US-10 pending |

## Current test count

202 passing, 100% line coverage of dashboard/ (CI floor 95%)
CI fails if coverage of `dashboard/` drops below 95%. The current figure is 100%.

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