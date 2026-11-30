# Delivery Metrics Dashboard

A Streamlit app that reads a Jira changelog export and answers three questions for a delivery manager reporting to leadership:

1. Will the committed scope for this sprint land, and how confident are we?
2. Is each team getting better or worse across recent sprints?
3. What is blocked, who owns unblocking it, and how long has it waited?

**Live demo:** https://rpernadeliverydashboard.streamlit.app/

The demo runs on synthetic data only. No company data is in this repository.

## What it shows

- **Team status** for one sprint on one report date: On track, At risk, Off track, Too early, or Not assessed, with the committed, expected, and done story points behind each status.
- **Speed**, shown as velocity in story points for assessed teams, and throughput in work items for teams that can't be measured in points.
- **Blocked items** with the owning team, the developer, and working days waiting, longest first.
- **Scope changes** per team: items added after the sprint started, and committed items removed, each with its points.
- **Where to look next** for At risk and Off track teams: prompts for estimation, scope, resourcing, and technical blockers, each stating its figure. These are prompts for the team lead, not causes.
- **A trend across sprints** for one team: throughput, velocity, cycle time, and three-sprint rolling velocity.
- **Leadership summary:** a downloadable HTML page with the team table, scope changes, prompts, blocked items, and legends, ready to print or attach.

Each column has a legend in the app. Each status and rule links back to a numbered decision in [CHANGELOG.md](CHANGELOG.md).

## How a status is decided

- **Expected** = committed points × working days elapsed ÷ working days in the sprint.
- **Shortfall** = (expected − done) ÷ committed.
- **At risk** from a 5% shortfall, **Off track** from 10%, using the percentage alone.
- **Too early** before working day 5 of a 10-day sprint.
- **Not assessed** if more than 20% of committed items have no story points, or if the team has no points at all. Blank points count as 1 point and are flagged, not hidden.

Thresholds, the holiday calendar, and the status mapping are in [config.yaml](config.yaml), not in code.

## Run it locally

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/raperna/delivery-dashboard.git
cd delivery-dashboard
uv sync --locked
uv run streamlit run app.py
```

Upload `data/synthetic_changelog.csv` in the sidebar. To generate it:

```bash
mkdir -p data
uv run python -c "from dashboard.synthetic import build_scenario_events as b; b().to_csv('data/synthetic_changelog.csv', index=False)"
```

## Run the tests

```bash
uv run ruff check .
uv run pytest -v
```

The