# GitHub Activity Analysis — CogniStream

## 1. Purpose and scope
This document analyses the cleaned GitHub events dataset to describe repository activity by event type, developer, repository and date. It is prepared as an analytical handoff for the Data Visualisation teammate.

**Data provenance:** The supplied file is marked `Data_Source = Synthetic` and `Data_Type = Synthetic_Test_Data`. Findings describe the simulated dataset only and must not be presented as observed behaviour of real developers.

## 2. Dataset profile
- Records: **5,807**
- Developers: **30**
- Repositories: **3**
- Projects: **3**
- Event categories: **7**
- Time coverage: **1 January 2025, 08:59:13** to **31 January 2025, 14:45:02**
- Missing cells: **0**
- Exact duplicate rows: **0**
- Duplicate Event_ID values: **0**

## 3. Event type distribution
| Event type | Events | Share |
|---|---:|---:|
| PushEvent | 2,082 | 35.86% |
| PullRequestEvent | 1,113 | 19.17% |
| IssuesEvent | 931 | 16.03% |
| PullRequestReviewEvent | 692 | 11.92% |
| CreateEvent | 531 | 9.14% |
| WatchEvent | 270 | 4.65% |
| ForkEvent | 188 | 3.24% |
| **Total** | **5,807** | **100.00%** |

**Interpretation:** PushEvent is the largest category, contributing about 35.9% of all recorded events. PullRequestEvent and IssuesEvent are the next largest categories. Push, pull-request, issue and review events together account for 4,818 events (82.97%), indicating that most recorded activity is concentrated in code-change and collaboration workflow event categories. These are event counts, not measures of coding time, productivity or code quality.

## 4. Developer activity distribution
Each of the 30 developers has at least one recorded event.

| Statistic | Events per developer |
|---|---:|
| Mean | 193.57 |
| Median | 194 |
| Standard deviation (sample) | 29.33 |
| Minimum | 153 |
| 25th percentile | 164 |
| 75th percentile | 214.5 |
| Maximum | 247 |

**Highest event counts:** DEV002 (247), DEV009 (245), DEV023 (233), DEV027 (230), DEV008 (225).

**Lowest event counts:** DEV017 (153), DEV013 (154), DEV018 (154), DEV010 (158), DEV001 (159).

**Interpretation:** The highest-count developer recorded 94 more events than the lowest-count developer. The mean and median are close, so the overall developer event-count distribution is not strongly pulled away from its centre by a single extreme value. Event totals alone should not be interpreted as individual performance rankings; role, task complexity and event semantics are not represented here.

## 5. Repository and project distribution
| Repository / corresponding project | Events | Share |
|---|---:|---:|
| cognistream/cognistream-api | 1,976 | 34.04% |
| cognistream/cognistream-dashboard | 1,943 | 33.47% |
| cognistream/cognistream-pipeline | 1,888 | 32.51% |

**Interpretation:** Activity is distributed relatively evenly across the three repositories. The largest-to-smallest difference is 88 events, or approximately 1.52 percentage points of the total. No single repository dominates the recorded activity.

## 6. Daily activity pattern
There is at least one event on each of the 31 dates.

| Statistic | Daily event count |
|---|---:|
| Mean | 187.32 |
| Median | 192 |
| Standard deviation (sample) | 35.84 |
| Minimum | 70 (31 January) |
| Maximum | 226 (16 January) |

**Interpretation:** The peak recorded date is 16 January with 226 events. The minimum is 31 January with 70 events. The final date is a partial observation window: the latest event in the file occurs at 14:45 on 31 January, so its lower count should not be compared directly with full-day totals without accounting for incomplete coverage.

## 7. Event mix by repository
| Repository | Create | Fork | Issues | Pull request | PR review | Push | Watch |
|---|---:|---:|---:|---:|---:|---:|---:|
| API | 185 | 69 | 326 | 372 | 211 | 726 | 87 |
| Dashboard | 182 | 62 | 293 | 382 | 227 | 708 | 89 |
| Pipeline | 164 | 57 | 312 | 359 | 254 | 648 | 94 |

**Interpretation:** PushEvent is the largest category in all three repositories. Dashboard has the highest pull-request count (382), while Pipeline has the highest pull-request review count (254). These differences can guide more detailed repository-level dashboard comparisons, but they do not by themselves establish differences in project performance.

## 8. Recommended visualisations for the dashboard teammate
1. **Event-type distribution:** horizontal bar chart using the event type count and percentage table.
2. **Developer activity:** sorted bar chart of total events for each Developer_ID; optionally add the mean (193.57) as a reference line.
3. **Repository activity share:** bar chart comparing the three repositories; a 100% share view is also suitable.
4. **Daily event trend:** line chart with date on the x-axis and daily event count on the y-axis. Clearly flag 31 January as a partial day.
5. **Repository × event type:** grouped or stacked bar chart using the cross-tabulation in Section 7.

Suggested dashboard KPI cards: total events (5,807), developers (30), repositories (3), event categories (7), and date coverage (1–31 January 2025). Add a visible **Synthetic Test Data** label.

## 9. Data dictionary for this analysis
- `Event_ID`: unique event identifier.
- `Developer_ID`: simulated developer identifier.
- `Event_Type`: GitHub event category.
- `Repository`: repository associated with the event.
- `Project_ID`: corresponding project identifier.
- `Timestamp`: recorded event timestamp.
- `Data_Source`, `Data_Type`: provenance fields identifying the data as synthetic test data.

## 10. Limitations and interpretation cautions
- GitHub repository events are not equivalent to lines of code, time spent coding, productivity or code quality.
- Event counts may be affected by how event categories are generated and logged.
- The final date has a partial observation window and should be annotated in daily trend comparisons.
- The dataset is synthetic; it is useful for testing the analysis and dashboard pipeline, not for claims about real developer behaviour.
- The dataset does not directly measure cognitive load, interruptions or flow state.

## 11. Reproducibility
All counts and summary statistics in this document were calculated from `GitHub_Events_Cleaned(1).csv` using pandas. Timestamp values were parsed as datetimes; event and repository distributions were calculated with frequency counts; developer and daily summaries were calculated by grouping on `Developer_ID` and calendar date respectively.
