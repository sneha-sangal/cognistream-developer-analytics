import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load dataset
folder = Path(__file__).parent
df = pd.read_csv(
    folder / "developer_activity_comparison.csv"
)

# Select platform columns
platforms = ["GitHub", "Jira", "Slack", "VS Code"]

# Set developer ID as index
df = df.set_index("Developer_ID")

# Normalize activity scores
normalized = df[platforms].apply(
    lambda x: (x - x.min()) / (x.max() - x.min())
    if x.max() != x.min() else 0
)

# Create heatmap
plt.figure(figsize=(10, 12))

sns.heatmap(
    normalized,
    cmap="YlGnBu",
    annot=True,
    fmt=".2f"
)

plt.title("Developer Activity Heatmap")
plt.xlabel("Platforms")
plt.ylabel("Developer ID")

plt.tight_layout()

# Save heatmap
plt.savefig(folder / "developer_activity_heatmap.png",
            dpi=300)

plt.show()