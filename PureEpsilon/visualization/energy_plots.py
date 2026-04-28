import numpy as np
import matplotlib.pyplot as plt

from PureEpsilon.data_loaders import (
    TotalEnergyLoader,
    PredictedTotalEnergyLoader,
)


class EnergyVisualizer:
    def __init__(self, metals=None):
        self.true_loader = TotalEnergyLoader()
        self.pred_loader = PredictedTotalEnergyLoader()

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

            all_true.extend(true_data["total_energy"])
            all_pred.extend(pred_data["predicted_total_energy"])

        return np.array(all_true), np.array(all_pred)

    # =========================
    # Compute MAE
    # =========================
    def compute_mae(self):
        all_true, all_pred = self._collect_all_data()
        return np.mean(np.abs(all_true - all_pred))

    # =========================
    # Parity Plot (Scalable Version)
    # =========================
    def plot_parity(self, save_path=None):

        # -------------------------
        # Color palette (24 metals)
        # -------------------------
        colors = [
            "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728",
            "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
            "#bcbd22", "#17becf", "#393b79", "#637939",
            "#8c6d31", "#843c39", "#7b4173", "#3182bd",
            "#e6550d", "#31a354", "#756bb1", "#636363",
            "#fdae6b", "#a1d99b", "#9e9ac8", "#c7e9c0"
        ]

        n_metals = len(self.metals)

        # -------------------------
        # Adaptive figure size (KEY FIX)
        # -------------------------
        if n_metals <= 8:
            fig, ax = plt.subplots(figsize=(4.5, 4.5))
        elif n_metals <= 16:
            fig, ax = plt.subplots(figsize=(5.2, 4.8))
        else:
            fig, ax = plt.subplots(figsize=(6.2, 5.0))

        # -------------------------
        # Styling
        # -------------------------
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.size": 11,
            "axes.labelsize": 12,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "figure.dpi": 300
        })

        all_true, all_pred = [], []

        # -------------------------
        # Plot per metal
        # -------------------------
        for i, metal in enumerate(self.metals):
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            true_vals = np.array(true_data["total_energy"])
            pred_vals = np.array(pred_data["predicted_total_energy"])

            all_true.extend(true_vals)
            all_pred.extend(pred_vals)

            ax.scatter(
                true_vals,
                pred_vals,
                s=50,
                color=colors[i % len(colors)],
                edgecolor="black",
                linewidth=0.6,
                alpha=0.8,
                label=metal,
                zorder=3
            )

        all_true = np.array(all_true)
        all_pred = np.array(all_pred)

        mae = np.mean(np.abs(all_true - all_pred))

        # -------------------------
        # Diagonal line
        # -------------------------
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())

        ax.plot(
            [min_val, max_val],
            [min_val, max_val],
            linestyle="--",
            linewidth=1.2,
            color="black",
            zorder=2
        )

        # -------------------------
        # Labels
        # -------------------------
        ax.set_xlabel("DFT Total Energy (eV)")
        ax.set_ylabel("Predicted Total Energy (eV)")

        # -------------------------
        # Closed box
        # -------------------------
        for spine in ax.spines.values():
            spine.set_visible(True)
            spine.set_linewidth(1.0)

        ax.set_aspect('equal', adjustable='box')

        # -------------------------
        # MAE box
        # -------------------------
        ax.text(
            0.05, 0.95,
            f"MAE = {mae:.3f} eV",
            transform=ax.transAxes,
            verticalalignment="top",
            fontsize=11,
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white",
                edgecolor="black",
                alpha=0.9
            )
        )

        # -------------------------
        # Adaptive legend (FIXED FOR 24 METALS)
        # -------------------------
        if n_metals <= 8:
            ax.legend(
                loc="center left",
                bbox_to_anchor=(0.98, 0.5),
                frameon=False,
                columnspacing=0.8,
                handletextpad=0.4,
                borderaxespad=0.2,
                fontsize=10
            )

        elif n_metals <= 16:
            ax.legend(
                loc="center left",
                bbox_to_anchor=(1.02, 0.5),
                frameon=False,
                ncol=2,
                columnspacing=0.7,
                handletextpad=0.4,
                borderaxespad=0.2,
                fontsize=9
            )

        else:
            ax.legend(
                loc="center left",
                bbox_to_anchor=(1.02, 0.5),
                frameon=False,
                ncol=3,
                columnspacing=0.6,
                handletextpad=0.3,
                borderaxespad=0.2,
                fontsize=8
            )

        # -------------------------
        # Grid
        # -------------------------
        ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.5)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=600, bbox_inches="tight")

        plt.show()

        return mae


# =========================
# Example usage
# =========================
if __name__ == "__main__":
    viz = EnergyVisualizer(metals="all")
    mae = viz.plot_parity("parity_all_metals.pdf")
    print(f"MAE (all metals): {mae:.4f} eV")
