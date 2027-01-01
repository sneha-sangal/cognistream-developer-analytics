# CogniStream Developer Analytics — Power BI Dashboard Progress

## Day 1 — Repository Setup & Dashboard Architecture Blueprint
* **Project Scope:** Designing a 3-page interactive **Power BI** reporting suite to analyze developer productivity, cognitive flow states, and workflow interruptions across **GitHub**, **Jira**, **Slack**, and **VS Code**.
* **Planned Dashboard Pages:**
  1. **Page 1 — Developer Productivity & Flow Overview:** Tracks total active developers, coding session duration, commit velocity, and uninterrupted focus blocks.
  2. **Page 2 — Workflow Interruptions & Context Switching:** Analyzes Slack message frequency, Jira ticket handoffs, and meeting/notification impact on deep-work states.
  3. **Page 3 — Cross-Tool Activity & Sprint Bottlenecks:** Correlates VS Code editor activity with Jira sprint completion rates and GitHub PR review turnaround times.
* **Data Dependency Status:** Awaiting cleaned and ID-mapped datasets from the data preparation pipeline (`Raw_Data` covering GitHub, Jira, Slack, and VS Code).

---

## Day 2 — Cleaned Dataset Ingestion & Schema Verification
* **Data Sources Connected:** Imported the four core **CogniStream Developer Analytics** datasets covering **GitHub** (commits and pull-request review events), **Jira** (sprint issues, statuses, and ticket handoffs), **Slack** (channel messages and notification timestamps), and **VS Code** (active editor sessions and focus blocks) into **Power BI Desktop**.
* **Developer ID Mapping & Model Schema:** Verified unified **Developer ID** keys across all four tables in Power BI Model view using one-to-many single-direction relationships linked to a central developer dimension and calendar date table to prevent double-counting and ambiguous filter paths.
* **Data Type & Null Audit:** Standardized timestamp columns to uniform date-time formats, confirmed numeric duration and count fields, and verified blank-value handling prior to DAX KPI creation.

---

## Day 3 — KPI Formulas & DAX Measure Definitions
* **Total Active Developers:** Counts distinct mapped developer profiles recording at least one coding, commit, issue, or messaging event within the selected date slicer (`DISTINCTCOUNT(Developer_Dim[Developer_ID])`).
* **Average Deep-Work Flow Hours:** Measures mean uninterrupted coding duration per developer session from VS Code telemetry after filtering out short fragmented bursts (`AVERAGE(VSCode_Activity[Focus_Duration_Hours])`).
* **Context-Switch Interruptions:** Tracks total Slack message spikes and mid-session tool switches occurring inside active coding windows to quantify focus fragmentation across engineering teams.
* **Commit Velocity & PR Turnaround Time:** Calculates total GitHub commits per sprint alongside average elapsed hours from pull-request creation to merge approval (`AVERAGE(GitHub_Activity[PR_Turnaround_Hours])`).

---

## Day 4 — Power BI Page 1: Developer Productivity & Flow Overview
* **Executive KPI Summary Row:** Built four top-level KPI cards on Page 1 displaying Total Active Developers, Average Deep-Work Flow Hours, Total Commit Velocity, and Average Pull-Request Turnaround Time, dynamically controlled by date-range and team slicers.
* **Coding Activity by Developer & Team:** Configured a horizontal clustered bar chart comparing uninterrupted VS Code focus hours and GitHub commit counts across active engineering contributors to spotlight top flow-state performers.
* **Cross-Tool Activity Distribution:** Added a donut chart breaking down recorded engineering events across GitHub, Jira, Slack, and VS Code so reviewers can compare coding time against coordination overhead at a glance.

---

## Day 5 — Page 1 Schema Alignment & Data Audit
* **Verified Cross-Table Keys:** Aligned Developer_ID and Project_ID across VSCode_Activity_Cleaned.csv, Jira_Issues_Cleaned.csv, GitHub_Events_Cleaned.csv, and Slack_Messages_Cleaned.csv covering COGNISTREAM-API, COGNISTREAM-PIPELINE, and COGNISTREAM-DASHBOARD.
* **Page 1 Telemetry Mapping:** Configured KPI cards and breakdowns using Duration_Seconds, Event_Type, Programming_Language, and Is_Context_Switch filtered to True for context-switch tracking.
* **Synthetic Data Governance:** Retained Data_Source and Data_Type audit attributes to document synthetic January 2025 activity records accurately across dashboard tooltips and executive reporting.

---

## Day 6 — Cinematic Page 1 Visual Layout & Theme Setup
* **Dark-Slate Canvas Styling:** Configured a 16:9 dark canvas (`#0B1120`) with rounded `#111827` visual containers, cyan border accents (`#22D3EE`), and centered header typography for executive readability.
* **Four Distinct Page 1 Visuals:** Paired the top KPI summary cards with a `Programming_Language` Treemap, a smooth `Duration_Seconds` Area chart by `Project_ID`, a `GitHub_Events_Cleaned` Ribbon chart by `Event_Type`, and a `VSCode_Activity_Cleaned` workflow Funnel chart.
* **Cross-Filter Verification:** Checked slicer alignment across `COGNISTREAM-API`, `COGNISTREAM-PIPELINE`, and `COGNISTREAM-DASHBOARD` ahead of Page 2 interruption modeling.

---

## Page 1 Complete — Developer Flow Telemetry Snapshot
* **Top-Line KPIs:** Verified `30` active developers, `44.30` seconds average session duration, `5.807K` distinct GitHub events, and `32.887K` context switches across January 2025 telemetry.
* **Four Distinct Visuals:** Completed Coding Effort by Language (Treemap across Python, TypeScript, JSON, CSS, YAML, and SQL), Daily Coding Flow by Project (Area chart across API, Dashboard, and Pipeline), GitHub Event Momentum by Day (Ribbon chart), and VS Code Workflow Actions (Funnel chart).

![Developer Flow Telemetry Dashboard](Screenshot%201.2.png?raw=true)
