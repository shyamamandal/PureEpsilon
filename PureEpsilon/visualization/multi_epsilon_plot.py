import matplotlib.pyplot as plt
import numpy as np


# =========================
# Publication Style (UNCHANGED)
# =========================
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


# =========================
# Multi-metal Scatter Plot
# =========================
def scatter_epsilon_multi(data_dict, save_path=None):

    if data_dict is None or len(data_dict) == 0:
        raise ValueError("Empty dataset provided")

    set_publication_style()

    # 24 distinct colors
    colors = [
        "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728",
        "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
        "#bcbd22", "#17becf", "#393b79", "#637939",
        "#8c6d31", "#843c39", "#7b4173", "#3182bd",
        "#e6550d", "#31a354", "#756bb1", "#636363",
        "#fdae6b", "#a1d99b", "#9e9ac8", "#c7e9c0"
    ]

    base_labels = list(next(iter(data_dict.values())).keys())

    labels = [
        lbl.replace("12-subsurface", "12 sub").replace("12-bulk", "12 bulk")
        for lbl in base_labels
    ]

    x = list(range(len(labels)))

    fig, ax = plt.subplots(figsize=(6, 4))

    metals = list(data_dict.keys())

    for i, (metal, data) in enumerate(data_dict.items()):

        values = [data[lbl] for lbl in base_labels]

        ax.scatter(
            x,
            values,
            s=80,
            color=colors[i],
            edgecolor="black",
            linewidth=0.7,
            zorder=3,
            label=metal
        )

    # =========================
    # FIXED: robust y-axis scaling
    # =========================
    all_values = [v for d in data_dict.values() for v in d.values()]

    y_min = np.min(all_values)
    y_max = np.max(all_values)

    range_val = y_max - y_min
    if range_val == 0:
        padding = 1.0
    else:
        padding = 0.08 * range_val

    ax.set_ylim(y_min - padding, y_max + padding)

    ax.set_xlabel("Coordination number")
    ax.set_ylabel("Energy [n, Z] (eV)")
    ax.set_title("Coordination number vs Epsilon values")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=0, ha="center")

    ax.tick_params(axis='both', which='major', direction='out', length=5)
    ax.minorticks_off()

    # =========================
    # Adaptive legend (ONLY column spacing changed)
    # =========================
    n_metals = len(data_dict)

    if n_metals <= 8:
        ax.legend(
            loc="center left",
            bbox_to_anchor=(0.97, 0.5),
            frameon=False,
            handletextpad ≈ 0.4
            columnspacing=0.15
        )
    elif n_metals <= 16:
        ax.legend(
            loc="center left",
            bbox_to_anchor=(0.97, 0.5),
            frameon=False,
            handletextpad ≈ 0.4
            ncol=2,
            columnspacing=0.15
        )
    else:
        ax.legend(
            loc="center left",
            bbox_to_anchor=(0.97, 0.5),
            frameon=False,
            handletextpad ≈ 0.4
            ncol=3,
            columnspacing=0.15
        )

    plt.tight_layout()
    plt.subplots_adjust(bottom=0.18)

    if save_path:
        plt.savefig(save_path, bbox_inches="tight")
    else:
        plt.show()

    plt.close()

    return fig


# =========================
# TEST DATA
# =========================
if __name__ == "__main__":

    test_data = {
        "Pt": {
            "6": -2.1,
            "7": -1.8,
            "8": -1.5,
            "9": -1.2,
            "10": -1.0,
            "11": -0.9,
            "12-subsurface": -0.8,
            "12-bulk": -0.7
        },
        "Au": {
            "6": -1.6,
            "7": -1.4,
            "8": -1.2,
            "9": -0.9,
            "10": -0.7,
            "11": -0.6,
            "12-subsurface": -0.5,
            "12-bulk": -0.4
        },
        "Ni": {
            "6": -2.4,
            "7": -2.0,
            "8": -1.7,
            "9": -1.3,
            "10": -1.1,
            "11": -1.0,
            "12-subsurface": -0.9,
            "12-bulk": -0.85
        }
    }

    scatter_epsilon_multi(test_data)
