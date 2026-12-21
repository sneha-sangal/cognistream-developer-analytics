import matplotlib.pyplot as plt


def plot_developer_activity(
    activity_counts,
    output_file="developer_activity.png"
):
    """
    Visualize activity counts for each developer.

    Parameters:
        activity_counts (dict): Developer IDs and activity counts.
        output_file (str): Path for saving the generated graph.

    Returns:
        None
    """

    if not activity_counts:
        raise ValueError("Activity data cannot be empty.")

    sorted_activity = sorted(
        activity_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    developers = [item[0] for item in sorted_activity]
    counts = [item[1] for item in sorted_activity]

    plt.figure(figsize=(10, 6))
    plt.bar(developers, counts)

    plt.title("Developer Activity Comparison")
    plt.xlabel("Developer ID")
    plt.ylabel("Activity Count")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300)
    plt.close()
