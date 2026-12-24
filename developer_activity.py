import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate the CSV file
folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / "developer_activity_comparison.csv")

# Calculate total activity per developer
platforms = ["GitHub", "Jira", "Slack", "VS Code"]

df["Total_Activity"] = df[platforms].sum(axis=1)

# Combine activity by developer
activity = df.groupby("Developer_ID")["Total_Activity"].sum()
activity = activity.sort_values(ascending=False)

# Create bar chart
plt.figure(figsize=(12, 6))
plt.bar(activity.index.astype(str), activity.values)

plt.title("Developer Activity Comparison")
plt.xlabel("Developer ID")
plt.ylabel("Total Activity Count")
plt.xticks(rotation=45)

plt.tight_layout()

# Save the visualization
plt.savefig(folder / "developer_activity.png", dpi=300)
plt.show()

print("Developer activity chart generated successfully.")