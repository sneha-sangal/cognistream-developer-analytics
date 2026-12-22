# Cleaned Dataset Quality Assessment

## Scope
Initial structural checks were performed on the four cleaned CSV files supplied for the CogniStream analysis workflow.

**Important provenance note:** All four files currently identify their records as `Data_Source = Synthetic` and `Data_Type = Synthetic_Test_Data`. They must therefore be described as synthetic test datasets, not as telemetry collected from real developers.

## Dataset Summary

| Dataset | Records | Columns | Unique developers | Date coverage |
|---|---:|---:|---:|---|
| GitHub Events | 5,807 | 8 | 30 | 1–31 Jan 2025 |
| Jira Issues | 856 | 11 | 30 | Created: 1–31 Jan 2025 |
| Slack Messages | 5,000 | 12 | 30 | 1–31 Jan 2025 |
| VS Code Activity | 32,887 | 12 | 30 | 1–31 Jan 2025 |

## Structural Quality Checks

| Dataset | Missing values | Exact duplicate rows |
|---|---:|---:|
| GitHub Events | 0 | 0 |
| Jira Issues | 431 | 0 |
| Slack Messages | 3,469 | 0 |
| VS Code Activity | 0 | 0 |

## Observations and Follow-up Checks

### GitHub Events
- Contains event ID, developer ID, event type, repository, project, timestamp and provenance fields.
- No missing values or exact duplicate rows were found in the initial check.
- Next: validate event-type categories, timestamp parsing and developer/project consistency.

### Jira Issues
- Contains issue, developer, project, issue type, priority, status and created/updated/resolved timestamps.
- The 431 missing values are in `Resolved_Timestamp`; these may be expected for unresolved issues and should be checked against `Status` before any imputation.
- Next: check timestamp ordering (created <= updated; resolved >= created when present) and status consistency.

### Slack Messages
- Contains message, developer, channel, timestamp, message type, thread and engagement-count fields.
- The 3,469 missing values are in `Parent_Message_ID`; these may represent messages that are not replies. Confirm against `Thread_ID` and `Message_Type` before treating them as data-quality errors.
- Next: validate thread relationships, message types and non-negative count fields.

### VS Code Activity
- Contains event, developer, timestamp, event type, file path, programming language, project, session, duration and context-switch indicator fields.
- No missing values or exact duplicate rows were found in the initial check.
- Next: validate event categories, non-negative durations, session boundaries and context-switch flag logic.

## Cross-Dataset Checks
- All four datasets contain 30 unique developer IDs and cover January 2025.
- This shared ID range and month make developer-level and time-based joins feasible in principle.
- Before joining, verify that the same developer ID refers to the same simulated person across every file, and check timestamp formats/time zones.
- Do not assume that matching IDs alone prove identity or behavioural equivalence.

## Limitations
- These files are marked synthetic test data. Results from them can validate the analysis pipeline and demonstrate methods, but cannot establish real-world developer behaviour.
- Slack messages are not automatically interruptions; GitHub events are not direct measures of coding time; VS Code activity duration is not verified active coding time.
- Flow state and cognitive load cannot be directly measured from these fields alone.
- Missing values should not be filled automatically where they have a meaningful interpretation (for example, unresolved Jira issues or top-level Slack messages).

## Next Analysis Steps
1. Confirm dataset provenance and shared developer-ID mapping with the team.
2. Complete semantic validation and timestamp checks.
3. Produce descriptive statistics for activity/event distributions and time patterns.
4. Derive session and context-switch indicators with clearly documented assumptions.
5. Keep each source separate where reliable cross-source matching is not established.
