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

    # Assume all metals share same labels
    base_labels = list(next(iter(data_dict.values())).keys())

    labels = [
        lbl.replace("12-subsurface", "12 sub").replace("12-bulk", "12 bulk")
        for lbl in base_labels
    ]

    x = list(range(len(labels)))

    fig, ax = plt.subplots(figsize=(6, 4))

    for metal, data in data_dict.items():
        # SAFER ordering (important)
        values = [data[lbl] for lbl in base_labels]

        ax.scatter(
            x,
            values,
            s=80,
            edgecolor="red",   # same style as your original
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
    # Adaptive legend (up to 24 metals)
    # =========================
    n_metals = len(data_dict)

    if n_metals <= 8:
        ax.legend(
            loc="center left",
            bbox_to_anchor=(0.97, 0.5),
            frameon=False
        )
    elif n_metals <= 16:
        ax.legend(
            loc="center left",
            bbox_to_anchor=(0.97, 0.5),
            frameon=False,
            ncol=2
        )
    else:  # up to 24 metals
        ax.legend(
            loc="center left",
            bbox_to_anchor=(0.97, 0.5),
            frameon=False,
            ncol=3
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
