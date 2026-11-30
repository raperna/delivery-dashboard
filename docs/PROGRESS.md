# Project progress

Updated at the end of each working session.

## Phase summary

| # | Phase | Status | Notes |
|---|---|---|---|
| 1 | Requirements | Done | Requirements v0.4 closed |
| 2 | Design | Done | Decisions D-001 to D-012 logged |
| 3 | Build | Done | All backlog logic built and tested, including US-07 and US-08 |
| 4 | Test | Done | Unit, scenario, edge-case, and scale tests. No automated UI tests |
| 5 | CI/CD | Done | Lint, tests, and a 95% coverage floor on every push |
| 6 | Deploy | Done | Live on Streamlit Community Cloud, synthetic data only |
| 7 | Portfolio | In progress | README and architecture note updated; final read-through on GitHub pending |

## Phase 3 step tracker

| Step | Item | Status | Test file |
|---|---|---|---|
| 1 | Repository skeleton | Done | test_config.py |
| 2 | CI pipeline | Done | All files, on every push |
| 3 | Loader and named missing-column errors | Done | test_loader.py |
| 4 | Labels parser | Done | test_parsers.py |
| 5 | Sprint parser (diff of full-list events) | Done | test_sprints.py |
| 6 | Story points default and Not assessed rule (D-019) | Done | test_status_points.py |
| 7 | Events table: labels on any date | Done | test_events.py |
| 8 | Sprint membership on any date | Done | test_sprint_state.py |
| 9 | Commitment at sprint start, with team (D-020) | Done | test_commitment.py |
| 10 | Points and status on any date (D-021) | Done | test_field_state.py |
| 11 | Working-day calendar (D-022) | Done | test_calendar.py |
| 12 | Team status rules (D-023, D-024) | Done | test_status.py |
| 13 | Team snapshot and team report (D-025, D-026) | Done | test_snapshot.py |
| 14 | Blocked items with owners (D-027, D-033) | Done | test_blocked.py |
| 15 | Metrics: throughput, velocity, cycle time (D-028 to D-030, D-036, D-037) | Done | test_metrics.py |
| 16 | Trend view across sprints (D-035, D-037) | Done | test_trends.py |
| 17 | Config connection and synthetic scenarios (D-031) | Done | test_settings.py, test_scenarios.py |
| 18 | Streamlit interface over build_report (D-032) | Done (manual check) | test_report.py |
| 19 | Scale check at 10,000 items (D-038, D-041) | Done | test_scale.py |
| 20 | Scope changes and where-to-look prompts (US-07, US-08; D-039, D-040) | Done | test_signals.py |
| 21 | Leadership summary download (D-043) | Done | test_summary.py |

## Current test count

202 passing. Line coverage of `dashboard/` is 100%. CI fails below 95%.

The per-file breakdown is generated from the suite, not typed in. To regenerate it, run:

```powershell
uv run pytest --collect-only -q | Select-String "::" | ForEach-Object { ($_ -split "::")[0] } | Group-Object | Select-Object Count, Name
```

## Next action

1. Confirm the live app shows the leadership summary button after the latest push.
2. Read the README on GitHub from top to bottom and fix any wording.
3. Close Phase 7.

## Open items

1. **Sprint dates are typed in.** Replace them with a sprint table once the Jira export is confirmed. Proposed columns: `sprint_id`, `sprint_name`, `board_id`, `state`, `start_date`, `end_date`.
2. **Admin export not yet requested.** Needed: changelog with status, Sprint, labels, assignee, and Story Points, plus the sprint list per board.
3. **Sprint names containing ", " are split.** The parser splits on comma-space. Test it against the real export.
4. **2027 local holidays unverified.** Only 2026 is in the holiday fixture. Verify from the Ajuntament `.ics` file before any 2027 sprint is shown.
5. **Kaggle licence not checked.** The repository holds no Kaggle data. Check the dataset licence before keeping the Kaggle mention in the README.
6. **Thresholds not backtested.** The 5% and 10% limits are untested against real sprint history.
7. **No automated UI tests.** The Streamlit page is checked by hand.
- **Scope changes** per team: items added after the sprint started, and committed items removed, each with its points.
- **Where to look next** for At risk and Off track teams: prompts for estimation, scope, resourcing, and technical blockers, each stating its figure. These are prompts for the team lead, not causes.
- **A trend across sprints** for one team: throughput, velocity, cycle time, and three-sprint rolling velocity.
- **Leadership summary:** a downloadable HTML page with the team table, scope changes, prompts, blocked items, and legends, ready to print or attach.

**Live demo:** https://rpernadeliverydashboard.streamlit.app/

The demo runs on synthetic data only. No company data is in this repository.

Each column has a legend in the app. Each status and rule links back to a numbered decision in [CHANGELOG.md](CHANGELOG.md).