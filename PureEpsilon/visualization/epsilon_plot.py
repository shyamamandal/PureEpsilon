import matplotlib.pyplot as plt


def set_publication_style():
    plt.rcParams.update({
        "font.size": 11,
        "axes.labelsize": 12,
        "axes.titlesize": 13,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.top": False,
        "ytick.right": False,
        "axes.linewidth": 1.0,
        "lines.linewidth": 1.5,
        "figure.dpi": 300,
        "savefig.dpi": 600,
    })


def scatter_epsilon(data, metal=None, save_path=None):

    if data is None or len(data) == 0:
        raise ValueError("Empty dataset provided")

    set_publication_style()

    labels = [
        lbl.replace("12-subsurface", "12 sub").replace("12-bulk", "12 bulk")
        for lbl in data.keys()
    ]
    values = list(data.values())

    x = list(range(len(labels)))

    fig, ax = plt.subplots(figsize=(6, 4))

    ax.scatter(
        x,
        values,
        s=80,
        color="red",
        edgecolor="red",
        linewidth=0.7,
        zorder=3
    )

    ax.set_ylim(min(values) - 1, max(values) + 1)

    ax.set_xlabel("Coordination number")
    ax.set_ylabel("Energy [n, Z] (eV)")

    if metal:
        ax.set_title(f"{metal}: Coordination number vs Epsilon values")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=0, ha="center")

    ax.tick_params(axis='both', which='major', direction='out', length=5)

    ax.minorticks_off()

    plt.tight_layout()
    plt.subplots_adjust(bottom=0.18)

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    else:
        plt.show()

    plt.close()

    return fig
