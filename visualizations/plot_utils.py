import matplotlib.pyplot as plt
from pathlib import Path


def save_plot(filename, output_dir="outputs"):
    """
    Save a visualization in high resolution.
    """

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path / filename, dpi=300,
                bbox_inches="tight")
    plt.close()

    print(f"Graph saved: {output_path / filename}")
