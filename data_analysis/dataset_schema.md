# Dataset Structure and Analytical Metrics

## 1. Introduction

This document defines the proposed dataset structure for the CogniStream project. The dataset will combine developer activity events from GitHub, Slack, Jira and VS Code ActivityWatch to analyse developer workflows, coding sessions and interruptions.

## 2. Data Sources

| Source | Data to be collected |
|---|---|
| GitHub | Commits, pull requests and repository activity |
| Slack | Messages, notifications and automated alerts |
| Jira | Task updates and status changes |
| VS Code ActivityWatch | IDE activity, active sessions and idle time |

## 3. Proposed Unified Dataset Structure

The integrated dataset will contain the following fields:

| Column | Description |
|---|---|
| event_id | Unique event identifier |
| developer_id | Unique developer identifier |
| timestamp | Date and time of the event |
| event_type | Type of developer activity |
| source | Origin of the event |
| session_id | Associated coding session |
| duration_minutes | Duration of activity, where available |
| project_id | Associated project identifier |
| is_notification | Indicates whether the event is a notification |
| is_automated | Indicates whether the event is automated |

## 4. Data Preprocessing Requirements

Before analysis, the collected data will undergo the following steps:

- Missing value identification and handling.
- Duplicate event detection.
- Timestamp standardisation.
- Data type validation.
- Chronological sorting.
- Integration of events from different sources.
- Validation of developer and project identifiers.

## 5. Proposed Analytical Metrics

The following metrics will be used to understand developer activity:

1. Total coding time – Overall time spent in active coding sessions.
2. Average session duration – Average length of coding sessions.
3. Longest uninterrupted session – Longest continuous coding period without identified interruptions.
4. Context switches – Number of transitions between different applications or activities.
5. Notification frequency – Number of notifications received during working sessions.
6. Interruption frequency – Number of events associated with interruptions.
7. Flow-state duration – Duration of sessions meeting the project's defined flow-state criteria.
8. Uninterrupted coding percentage – Proportion of coding time spent without identified interruptions.

## 6. Flow-State Identification

Flow-state sessions will be estimated using activity-based indicators such as coding duration, IDE activity, idle periods and interruption events.

A preliminary threshold of 90 minutes of uninterrupted coding can be evaluated as a possible flow-state criterion. This threshold will be validated and refined after examining the actual dataset.

## 7. Tools and Technologies

- Python
- Polars
- ClickHouse
- Apache Airflow
- Jupyter Notebook

## 8. Expected Outcome

The proposed dataset structure and analytical metrics will provide a foundation for data preprocessing, exploratory data analysis and developer flow-state analytics in CogniStream.

**Note:** This document describes the proposed dataset structure and methodology. Actual analytical results will be generated after dataset collection and validation.
