import matplotlib.pyplot as plt


def plot_developer_activity(activity_counts):
    """
    Plot activity counts for each developer.
    """

    developers = list(activity_counts.keys())
    counts = list(activity_counts.values())

    plt.figure(figsize=(10, 6))
    plt.bar(developers, counts)

    plt.title("Developer Activity Comparison")
    plt.xlabel("Developer")
    plt.ylabel("Activity Count")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("developer_activity.png")
    plt.show()
