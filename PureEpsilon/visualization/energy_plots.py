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
    # Parity Plot (Improved)
    # =========================
    def plot_parity(self, save_path=None):
        all_true, all_pred = self._collect_all_data()
        mae = np.mean(np.abs(all_true - all_pred))

        # -------------------------
        # Global styling
        # -------------------------
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.size": 14,
            "axes.labelsize": 16,
            "xtick.labelsize": 13,
            "ytick.labelsize": 13,
            "figure.dpi": 300
        })

        fig, ax = plt.subplots(figsize=(5.5, 5.5))

        # -------------------------
        # Scatter (better styling)
        # -------------------------
        ax.scatter(
            all_true,
            all_pred,
            s=35,                    # marker size
            alpha=0.7,
            edgecolors="black",      # crisp edges
            linewidths=0.4
        )

        # -------------------------
        # Diagonal reference line
        # -------------------------
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())

        ax.plot(
            [min_val, max_val],
            [min_val, max_val],
            linestyle="--",
            linewidth=1.5
        )

        # -------------------------
        # Labels
        # -------------------------
        ax.set_xlabel("DFT Total Energy (eV)")
        ax.set_ylabel("Predicted Total Energy (eV)")

        # -------------------------
        # Clean axes
        # -------------------------
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.spines["left"].set_linewidth(1.2)
        ax.spines["bottom"].set_linewidth(1.2)

        # Equal aspect for true parity
        ax.set_aspect('equal', adjustable='box')

        # -------------------------
        # MAE box (refined)
        # -------------------------
        ax.text(
            0.05, 0.95,
            f"MAE = {mae:.3f} eV",
            transform=ax.transAxes,
            verticalalignment="top",
            fontsize=13,
            bbox=dict(
                boxstyle="round,pad=0.3",
                facecolor="white",
                edgecolor="black",
                alpha=0.9
            )
        )

        # -------------------------
        # Optional grid (subtle)
        # -------------------------
        ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.5)

        plt.tight_layout()

        # -------------------------
        # Save (high quality)
        # -------------------------
        if save_path:
            plt.savefig(save_path, dpi=600, bbox_inches="tight")

        plt.show()

        return mae
