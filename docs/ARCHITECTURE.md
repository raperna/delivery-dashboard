# Architecture

## The short version

The dashboard is a set of pure Python functions over a changelog table, with a Streamlit page on top. Every number on screen comes from a function that has a test with a hand-worked answer. The page only lays out what those functions return.

## Layers

```mermaid
flowchart TD
    CSV[Jira changelog CSV] --> L[loader.py: check columns, name what is missing]
    L --> E[events.py: replay changes to any date]
    E --> C[commitment.py: who is in the sprint at its start, and which team]
    E --> P[events.py: points at start, status at report date]
    C --> S[snapshot.py: one team's items]
    P --> S
    S --> T[status.py: status, speed, velocity, throughput]
    T --> SG[signals.py: scope changes, facts, prompts]
    SG --> R[report.py: one sprint on one date]
    T --> R
    E --> B[blocked.py: blocked items, owners, working days waiting]
    B --> R
    R --> A[app.py: display only]
    TR[trends.py: one team across sprints] --> T
    TR --> A
```

Each layer answers one question and depends only on the layers above it.

| Module | Question it answers | Key rule |
|---|---|---|
| `loader.py` | Is the file usable? | Checks the header before reading rows, and names missing columns |
| `events.py` | What was true on this date? | Replays each field's changes up to and including the date |
| `commitment.py` | What was in the sprint when it started? | Membership and team are read at
| `summary.py` | What goes in the leadership page? | Formats the report structure as one HTML file; no rules of its own (D-043) |