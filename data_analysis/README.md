# Data Analysis – CogniStream

## 1. Overview

This module focuses on analysing developer activity patterns to understand coding behaviour, uninterrupted work sessions, context switching and interruptions during software development.

The objective is to identify patterns associated with developer flow states and understand how external notifications and task switching affect coding sessions.

## 2. Objectives

- Analyse developer activity across different platforms.
- Identify uninterrupted coding sessions.
- Measure the frequency of context switching.
- Analyse the impact of notifications on coding activities.
- Identify patterns in developer productivity over time.
- Generate meaningful insights to support the project dashboard.

## 3. Dataset Requirements

The analysis will use developer activity data collected from four primary sources:

1. **GitHub:** Commit activity, pull requests and repository events.
2. **Slack:** Messages, notifications and automated alerts.
3. **Jira:** Task updates, issue status changes and assignments.
4. **VS Code ActivityWatch:** IDE usage, active sessions and idle periods.

The datasets will be integrated using common identifiers and timestamps.

## 4. Data Preprocessing

The following preprocessing activities will be performed:

- Checking for missing values.
- Identifying and removing duplicate records.
- Handling inconsistent timestamps.
- Standardising event types and data formats.
- Checking developer identifiers.
- Organising events chronologically.
- Integrating data from multiple sources.

Python and Polars will be used for data processing and transformation.

## 5. Exploratory Data Analysis (EDA)

Exploratory analysis will focus on:

- Distribution of developer activity.
- Coding activity across different time periods.
- Frequency of GitHub commits.
- Slack notification patterns.
- IDE usage and idle time.
- Duration and frequency of coding sessions.
- Differences between interrupted and uninterrupted sessions.

## 6. Flow-State Analysis

Flow-state analysis will focus on identifying periods of sustained coding activity.

The analysis will consider:

- Duration of uninterrupted coding sessions.
- Gaps between coding activities.
- Frequency of interruptions.
- Context switches between applications.
- Coding activity before and after interruptions.

Flow-state classification rules will be established and validated using the available activity data. Activity-based indicators will be treated as estimates rather than direct measurements of cognitive load.

## 7. Key Analytical Metrics

The following metrics are proposed:

- Total coding duration.
- Average coding session duration.
- Longest uninterrupted coding session.
- Number of context switches.
- Notification frequency.
- Total interruption events.
- Flow-state session duration.
- Percentage of uninterrupted coding time.

## 8. Tools and Technologies

- Python
- Polars
- ClickHouse
- Apache Airflow
- Jupyter Notebook

## 9. Expected Outcomes

The analysis is expected to provide insights into developer activity patterns, identify common sources of interruptions, measure uninterrupted coding periods and generate analytical findings for the CogniStream dashboard.

## 10. Future Work

Further work will include dataset integration, data cleaning, exploratory data analysis, analytical metric calculation, flow-state identification and preparation of visualizations for dashboard development.
