# Data Analysis Plan

## 1. Objective
The objective is to analyse developer activity patterns and identify indicators of uninterrupted work sessions, interruptions, and context switching.

## 2. Data Preprocessing
Once the dataset is available, the following steps will be performed:
- Check for missing values.
- Remove duplicate records.
- Convert timestamps into a consistent datetime format.
- Standardise column names and event types.
- Handle inconsistent or invalid records.
- Combine data from GitHub, Slack, and Jira where possible.

## 3. Exploratory Data Analysis (EDA)
The analysis will include:
- Distribution of developer activity across different days.
- Activity patterns by hour and day.
- Frequency of GitHub events and Jira updates.
- Distribution of different event types.
- Trends in developer activity over time.

## 4. Flow-State and Interruption Analysis
The project will explore:
- Time gaps between consecutive activity events.
- Periods of continuous activity.
- Frequency of interruptions, where notification data is available.
- Context switching between different platforms or tasks.

These indicators will be treated as proxies and not as direct measurements of a developer's actual mental state.

## 5. Expected Outcomes
- Identification of developer activity patterns.
- Insights into periods of continuous and interrupted activity.
- Understanding of context-switching patterns.
- Data-driven findings to support the project dashboard.

## 6. Tools
- Python
- Polars
- Pandas (if required)
- Matplotlib
- Seaborn
