# Exploratory Data Analysis (EDA) Metrics

## 1. Objective

The objective of this analysis is to examine developer activity patterns using GitHub, Slack, and VS Code datasets. The analysis will focus on understanding development activity, communication patterns, coding sessions, and potential interruptions.

## 2. Developer Activity Analysis

The following metrics will be examined:

- Total number of activity events per developer.
- Average number of events per developer.
- Frequency of developer activity across different days.
- Distribution of activity across developers.
- Identification of highly active and less active developers.

## 3. Event Type Analysis

Different event types will be examined to understand the nature of developer activities.

- Frequency of each event type.
- Percentage distribution of event types.
- Most frequently occurring events.
- Comparison of coding-related and non-coding-related events.

## 4. Time-Based Activity Analysis

Timestamp information will be used to understand when developers are active.

- Daily activity frequency.
- Hourly activity distribution.
- Average activity across working days.
- Identification of periods with high and low activity.
- Comparison of activity patterns across different developers.

## 5. Coding Session Analysis

VS Code activity records will be used to examine developer session patterns.

- Number of sessions per developer.
- Average session duration.
- Minimum and maximum session duration.
- Number of events within each session.
- Time gaps between consecutive activities.
- Distribution of session lengths.

Session duration will be treated as an estimated activity-window measure rather than verified coding time.

## 6. Context Switching Analysis

Context switching will be examined using available activity records.

- Frequency of file switches.
- Number of distinct files accessed within a session.
- Number of distinct projects accessed.
- Frequency of transitions between different activity types.
- Comparison of context-switching patterns across developers.

## 7. Communication Activity Analysis

Slack data will be examined to understand communication patterns.

- Total messages per developer.
- Average messages per developer.
- Daily message frequency.
- Hourly communication patterns.
- Distribution of messages across channels.
- Frequency of communication activity during coding sessions, where timestamps can be aligned.

## 8. Cross-Dataset Analysis

Where developer identifiers and timestamps can be reliably matched, the following relationships will be examined:

- Relationship between coding activity and Slack communication frequency.
- Comparison of developer activity across GitHub, Slack, and VS Code.
- Frequency of communication events during estimated coding sessions.
- Patterns of activity gaps and communication interruptions.

Datasets that cannot be reliably matched will be analysed separately.

## 9. Statistical Summary

The following descriptive statistical measures will be used wherever applicable:

- Mean
- Median
- Mode
- Minimum and Maximum
- Standard Deviation
- Frequency and Percentage Distribution

These measures will help summarise developer activity and identify variations in activity patterns.

## 10. Limitations and Considerations

- GitHub events do not directly represent coding duration.
- Slack messages do not necessarily indicate interruptions.
- VS Code activity records in the synthetic dataset are simulated.
- Session durations and context switches are indirect indicators of developer activity.
- Actual cognitive load and flow state cannot be directly established using these datasets alone.
- Synthetic data must be clearly distinguished from real collected data.

## 11. Expected Outcome

The analysis aims to identify patterns in developer activity, communication frequency, coding sessions, and context switching. These findings will provide indicators that may help the project explore developer flow-state patterns and potential interruptions without claiming direct measurement of cognitive load.
