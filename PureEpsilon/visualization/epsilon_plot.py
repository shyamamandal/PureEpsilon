import matplotlib.pyplot as plt


def scatter_epsilon(data, metal=None, save_path=None, **kwargs):
    """
    Scatter plot of surface coordination vs epsilon.

    Parameters
    ----------
    data : dict
        {surface_label: epsilon_value}
    metal : str, optional
        Metal name for title
    save_path : str, optional
        If given, saves figure instead of showing
    **kwargs :
        Future extensions (ignored for now, keeps API flexible)
    """

    # Extract data
    labels = list(data.keys())
    values = list(data.values())

    # Convert categorical labels to positions (safe plotting)
    x = range(len(labels))

    plt.figure()

    plt.scatter(x, values)

    plt.xlabel("Surface Coordination")
    plt.ylabel("Epsilon (eV)")

    if metal:
        plt.title(f"{metal}: Surface vs Epsilon")

    plt.xticks(x, labels, rotation=45)
    plt.tight_layout()

    # Save or show
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")
    else:
        plt.show()

    plt.close()
