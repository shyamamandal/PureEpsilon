import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

from PureEpsilon.data_loaders import (
    SurfaceEnergyLoader,
    PredictedSurfaceEnergyLoader,
)


class SurfaceEnergyVisualizer:
    def __init__(self, metals=None):
        self.true_loader = SurfaceEnergyLoader()
        self.pred_loader = PredictedSurfaceEnergyLoader()

        all_metals = sorted(
            set(self.true_loader.list_metals()) &
            set(self.pred_loader.list_metals())
        )

        if metals is None:
            self.metals = all_metals
        elif isinstance(metals, str):
            self.metals = all_metals if metals == "all" else [metals]
        elif isinstance(metals, (list, tuple)):
            self.metals = list(metals)
        else:
            raise TypeError("metals must be None, string, or list")

        invalid = set(self.metals) - set(all_metals)
        if invalid:
            raise ValueError(f"Invalid metals: {invalid}")

    # =========================
    # Collect data
    # =========================
    def _collect_all_data(self):
        all_true, all_pred = [], []

        for metal in self.metals:
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            all_true.extend(true_data["surface_energy"])
            all_pred.extend(pred_data["predicted_surface_energy"])

        return np.array(all_true), np.array(all_pred)

    # =========================
    # Compute MAE
    # =========================
    def compute_mae(self):
        all_true, all_pred = self._collect_all_data()
        return np.mean(np.abs(all_true - all_pred))

    # =========================
    # Publication-Style Parity Plot
    # =========================
    def plot_parity(self, save_path=None, axis_limits=None):

        # -------------------------
        # Metal colors (fixed)
        # -------------------------
        metal_colors = {
            'Ti': "#1f77b4",
            'V': "#ff7f0e",
            'Cr': "#2ca02c",
            'Mn': "#d62728",
            'Fe': "#9467bd",
            'Co': "#8c564b",
            'Ni': "#e377c2",
            'Cu': "#7f7f7f",
            'Zr': "#bcbd22",
            'Nb': "#17becf",
            'Mo': "#393b79",
            'Tc': "#637939",
            'Ru': "#8c6d31",
            'Rh': "#843c39",
            'Pd': "#7b4173",
            'Ag': "#3182bd",
            'Hf': "#e6550d",
            'Ta': "#31a354",
            'W': "#756bb1",
            'Re': "#636363",
            'Os': "#fdae6b",
            'Ir': "#a1d99b",
            'Pt': "#9e9ac8",
            'Au': "#c7e9c0"
        }

        # -------------------------
        # Styling
        # -------------------------
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.size": 10,
            "axes.labelsize": 12,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "figure.dpi": 300
        })

        # -------------------------
        # Figure
        # -------------------------
        fig, ax = plt.subplots(figsize=(6, 6))

        all_true, all_pred = [], []

        # -------------------------
        # Scatter per metal
        # -------------------------
        for metal in self.metals:

            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            true_vals = np.array(true_data["surface_energy"])
            pred_vals = np.array(pred_data["predicted_surface_energy"])

            all_true.extend(true_vals)
            all_pred.extend(pred_vals)

            ax.scatter(
                true_vals,
                pred_vals,
                s=80,
                color=metal_colors[metal],
                edgecolor="black",
                linewidth=0.7,
                alpha=0.85,
                label=metal,
                zorder=3
            )

        all_true = np.array(all_true)
        all_pred = np.array(all_pred)

        # -------------------------
        # MAE
        # -------------------------
        mae = np.mean(np.abs(all_true - all_pred))

        # -------------------------
        # Axis limits  <-- ONLY CHANGES ARE HERE
        # -------------------------
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())

        padding = 20
        min_val -= padding
        max_val += padding

        if axis_limits is not None:
            min_val, max_val = axis_limits

        ax.set_xlim(min_val, max_val)
        ax.set_ylim(min_val, max_val)

        span = max_val - min_val
        tick_step = round(span / 5, -1)
        if tick_step == 0:
            tick_step = 50

        ax.xaxis.set_major_locator(MultipleLocator(tick_step))
        ax.yaxis.set_major_locator(MultipleLocator(tick_step))

        # -------------------------
        # Parity line
        # -------------------------
        ax.plot(
            [min_val, max_val],
            [min_val, max_val],
            linestyle="--",
            linewidth=1.0,
            color="black",
            alpha=0.8,
            zorder=2
        )

        # -------------------------
        # Labels
        # -------------------------
        ax.set_xlabel("DFT Surface Energy (meV/Å²)", fontsize=12)
        ax.set_ylabel("Model Surface Energy (meV/Å²)", fontsize=12)

        # -------------------------
        # Square aspect
        # -------------------------
        ax.set_aspect('equal', adjustable='box')

        # -------------------------
        # Axes styling
        # -------------------------
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_linewidth(1.0)

        ax.tick_params(
            direction="out",
            length=5,
            width=1
        )

        # -------------------------
        # MAE box
        # -------------------------
        ax.text(
            0.05,
            0.95,
            f"MAE = {mae:.3f} meV/Å²",
            transform=ax.transAxes,
            verticalalignment="top",
            fontsize=9,
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white",
                edgecolor="black",
                alpha=0.9
            )
        )

        # -------------------------
        # Legend (adaptive)
        # -------------------------
        n_metals = len(self.metals)

        if n_metals <= 8:
            ax.legend(
                loc="center left",
                bbox_to_anchor=(1.02, 0.5),
                frameon=False,
                fontsize=12
            )
        elif n_metals <= 16:
            ax.legend(
                loc="center left",
                bbox_to_anchor=(1.02, 0.5),
                frameon=False,
                ncol=2,
                fontsize=11
            )
        else:
            ax.legend(
                loc="center left",
                bbox_to_anchor=(1.02, 0.5),
                frameon=False,
                ncol=3,
                fontsize=10
            )

        # -------------------------
        # Grid
        # -------------------------
        ax.grid(
            True,
            linestyle="--",
            linewidth=0.4,
            alpha=0.5
        )

        plt.tight_layout()

        if save_path:
            plt.savefig(
                save_path,
                dpi=600,
                bbox_inches="tight"
            )

        fig.subplots_adjust(
            bottom=0.16,
            left=0.16
        )

        plt.show()

        return mae


# =========================
# Example usage
# =========================
if __name__ == "__main__":

    viz = SurfaceEnergyVisualizer(metals="all")

    mae = viz.plot_parity(
        "surface_energy_parity_all_metals.pdf"
    )

    print(f"MAE (all metals): {mae:.4f} meV/Å²")
