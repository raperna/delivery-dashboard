from html import escape

LEGEND = [
    ("Status", "On track, At risk (shortfall of 5% or more), Off track (shortfall of 10% or more), Too early (before working day 5), or Not assessed."),
    ("Committed (story points)", "Story points committed at the end of the sprint's start day. Blank for Not assessed teams."),
    ("Expected by today (story points)", "Committed points multiplied by working days elapsed, divided by working days in the sprint."),
    ("Done (story points)", "Committed points Done on the report date."),
    ("Shortfall (%)", "(Expected minus Done) divided by Committed. Positive means behind plan."),
    ("Velocity (story points)", "Points Done, for teams assessed on points."),
    ("Throughput (work items)", "Committed items Done, for teams not assessed on points."),
    ("Working days waiting", "Working days after the block date, up to the report date."),
]

CSS = """
body { font-family: Arial, sans-serif; margin: 2em; color: #111; }
h1 { font-size: 1.6em; }
h2 { font-size: 1.2em; margin-top: 1.6em; }
table { border-collapse: collapse; width: 100%; margin-top: 0.5em; }
th, td { border: 1px solid #999; padding: 4px 8px; text-align: left; }
th { background: #eee; }
td.num { text-align: right; }
dt { font-weight: bold; margin-top: 0.4em; }
@media print { body { margin: 1em; } }
"""


def _cell(value):
    if value is None:
        return ""
    if isinstance(value, float):
        return f"{value:.1f}"
    return escape(str(value))


def _percent(value):
    if value is None:
        return ""
    return f"{value * 100:.1f}%"


def _table(header, rows):
    head = "".join("<th>" + name + "</th>" for name in header)
    return "<table><tr>" + head + "</tr>" + "".join(rows) + "</table>"


def _row(cells, numeric):
    parts = []
    for index, cell in enumerate(cells):
        css = " class='num'" if index in numeric else ""
        parts.append("<td" + css + ">" + cell + "</td>")
    return "<tr>" + "".join(parts) + "</tr>"


def _team_table(teams):
    header = ["Team", "Status", "Committed (story points)",
          "Expected by today (story points)", "Done (story points)",
          "Shortfall (%)", "Velocity (story points)", "Throughput (work items)"]
    rows = []
    for row in teams:
        na = row["speed"] == "N/A"
        velocity = "N/A" if na else _cell(row["velocity"])
        throughput = "N/A" if na else _cell(row["throughput"])
        rows.append(_row([
            escape(row["team"]),
            escape(row["status"]),
            _cell(row["committed"]),
            _cell(row["expected"]),
            _cell(row["done"]),
            _percent(row["shortfall"]),
            velocity,
            throughput,
        ], numeric={2, 3, 4, 5, 6, 7}))
    return _table(header, rows)


def _scope_table(teams):
    header = ["Team", "Added (items)", "Added (points)",
              "Removed (items)", "Removed (points)"]
    rows = []
    for row in teams:
        scope = row["scope"]
        rows.append(_row([
            escape(row["team"]),
            str(scope["added"]["count"]),
            _cell(scope["added"]["points"]),
            str(scope["removed"]["count"]),
            _cell(scope["removed"]["points"]),
        ], numeric={1, 2, 3, 4}))
    return _table(header, rows)


def _prompts(teams):
    sections = []
    for row in teams:
        if not row["prompts"]:
            continue
        items = "".join(
            # "<li>" + escape(p["area"]) + ": " + escape(p["text"]) + "</li>"
            "<li><b>" + escape(p["area"]) + ":</b> " + escape(p["text"]) + "</li>"

            for p in row["prompts"]
        )
        heading = escape(row["team"]) + " (" + escape(row["status"]) + ")"
        sections.append("<h3>" + heading + "</h3><ul>" + items + "</ul>")
    if not sections:
        return "<p>No At risk or Off track teams on this date.</p>"
    return "".join(sections)


def _blocked_table(blocked):
    if not blocked:
        return "<p>No blocked items on this date.</p>"
    header = ["Issue", "Team", "Team check", "Developer",
              "Waiting since", "Working days waiting"]
    rows = []
    for item in blocked:
        rows.append(_row([
            escape(str(item["key"])),
            escape(str(item["team"])),
            escape(str(item["team_flag"])),
            _cell(item["developer"]),
            escape(str(item["waiting_since"])),
            str(item["days_waiting"]),
        ], numeric={5}))
    return _table(header, rows)


def _legend():
    items = "".join(
        "<dd><b>" + escape(name) + ":</b> " + escape(text) + "</dd>"
        for name, text in LEGEND
    )
    return "<dl>" + items + "</dl>"


def summary_html(report, sprint_name, report_date):
    """A self-contained HTML leadership summary (D-043).

    Every figure comes from the report structure, so the page cannot show numbers
    the screen does not show. Text from the changelog is escaped.
    """
    title = escape(sprint_name)
    subtitle = (
        "Report date " + escape(report_date)
        + " · Working day " + str(report["elapsed_days"])
        + " of " + str(report["sprint_days"])
    )
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        "<title>Delivery summary: " + title + "</title>\n"
        "<style>" + CSS + "</style>\n"
        "</head>\n"
        "<body>\n"
        "<h1>Delivery summary: " + title + "</h1>\n"
        "<p>" + subtitle + "</p>\n"
        "<h2><u>Team status</u></h2>\n" + _team_table(report["teams"]) + "\n"
        "<h2><u>Scope changes after the sprint started</u></h2>\n" + _scope_table(report["teams"]) + "\n"
        "<h2><u>Items to monitor:</u></h2>\n"
        + _prompts(report["teams"]) + "\n"
        "<h2><u>Blocked items</u></h2>\n" + _blocked_table(report["blocked"]) + "\n"
        "<h2>Legend:</h2> " + _legend() + "\n"
        "</body>\n"
        "</html>\n"
    )