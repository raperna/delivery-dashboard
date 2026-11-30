from dashboard.summary import summary_html

REPORT = {
    "elapsed_days": 5,
    "sprint_days": 10,
    "teams": [
        {
            "team": "Backend",
            "status": "On track",
            "speed": "velocity",
            "committed": 4.0,
            "expected": 2.0,
            "done": 2.0,
            "shortfall": 0.0,
            "velocity": 2.0,
            "throughput": None,
            "scope": {"added": {"count": 0, "points": 0}, "removed": {"count": 0, "points": 0}},
            "prompts": [],
        },
        {
            "team": "QA",
            "status": "Not assessed",
            "speed": "throughput",
            "committed": None,
            "expected": None,
            "done": None,
            "shortfall": None,
            "velocity": None,
            "throughput": 0,
            "scope": {"added": {"count": 0, "points": 0}, "removed": {"count": 0, "points": 0}},
            "prompts": [],
        },
    ],
    "blocked": [
        {
            "key": "DEMO-BLK-1",
            "team": "Team Unassigned",
            "team_flag": "no_team",
            "developer": None,
            "waiting_since": "2026-03-03",
            "days_waiting": 3,
        },
    ],
}


def test_summary_is_a_complete_html_document():
    html = summary_html(REPORT, "Sprint 29", "2026-03-06")
    assert html.startswith("<!DOCTYPE html>")
    assert html.rstrip().endswith("</html>")


def test_summary_has_no_external_resources():
    html = summary_html(REPORT, "Sprint 29", "2026-03-06")
    assert "<script" not in html
    assert "http://" not in html
    assert "https://" not in html
    assert '<link' not in html


def test_summary_shows_sprint_and_report_date():
    html = summary_html(REPORT, "Sprint 29", "2026-03-06")
    assert "Sprint 29" in html
    assert "2026-03-06" in html


def test_summary_shows_team_figures_and_blank_for_not_assessed():
    html = summary_html(REPORT, "Sprint 29", "2026-03-06")
    assert "Backend" in html
    assert "On track" in html
    assert "Not assessed" in html


def test_summary_escapes_text_from_the_changelog():
    report = {**REPORT, "blocked": [{
        **REPORT["blocked"][0],
        "key": "<script>alert(1)</script>",
    }]}
    html = summary_html(report, "Sprint 29", "2026-03-06")
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;" in html


def test_summary_includes_legends():
    html = summary_html(REPORT, "Sprint 29", "2026-03-06")
    assert "Shortfall" in html
    assert "Working days waiting" in html


def test_summary_states_when_no_blocked_items():
    report = {**REPORT, "blocked": []}
    html = summary_html(report, "Sprint 29", "2026-03-06")
    assert "No blocked items" in html