import matplotlib.pyplot as plt


def set_publication_style():
    plt.rcParams.update({
        "font.size": 11,
        "axes.labelsize": 12,
        "axes.titlesize": 13,
        "xtick.direction": "in",
        "ytick.direction": "in",
        "lines.linewidth": 1.5,
        "figure.dpi": 300,
        "savefig.dpi": 600,
    })


def scatter_epsilon(data, metal=None, save_path=None, **kwargs):

    if data is None or len(data) == 0:
        raise ValueError("Empty dataset provided")

    set_publication_style()

    labels = list(data.keys())
    values = list(data.values())

    x = range(len(labels))

    plt.figure(figsize=(6, 4))

    plt.scatter(x, values, s=50, edgecolor="black", linewidth=0.5)

    plt.xlabel("Surface Coordination")
    plt.ylabel("Epsilon (eV)")

    if metal:
        plt.title(f"{metal}: Surface vs Epsilon")

    plt.xticks(x, labels, rotation=45, ha="right")

    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")

    fig = plt.gcf()

    if not save_path:
        plt.show()

    plt.close()

    return fig
