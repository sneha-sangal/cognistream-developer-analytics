import matplotlib.pyplot as plt


def plot_focus_session_duration(developers, durations):
    """Plot average focus session duration."""

    plt.figure(figsize=(10, 6))
    plt.bar(developers, durations)

    plt.title("Average Focus Session Duration")
    plt.xlabel("Developer")
    plt.ylabel("Duration (Minutes)")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("focus_session_duration.png")
    plt.show()
