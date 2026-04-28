import numpy as np
import matplotlib.pyplot as plt

from PureEpsilon.data_loaders import (
    TotalEnergyLoader,
    PredictedTotalEnergyLoader,
)


class EnergyVisualizer:
    def __init__(self):
        self.true_loader = TotalEnergyLoader()
        self.pred_loader = PredictedTotalEnergyLoader()

        self.metals = sorted(
            set(self.true_loader.list_metals()) &
            set(self.pred_loader.list_metals())
        )

    # =========================
    # Collect all data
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
    # Compute overall MAE
    # =========================
    def compute_mae(self):
        all_true, all_pred = self._collect_all_data()
        mae = np.mean(np.abs(all_true - all_pred))
        return mae

    # =========================
    # Parity Plot (FINAL)
    # =========================
    def plot_parity(self, save_path=None):
        all_true, all_pred = self._collect_all_data()

        # Compute MAE
        mae = np.mean(np.abs(all_true - all_pred))

        # ===== Plot =====
        plt.figure(figsize=(6, 6))
        plt.scatter(all_true, all_pred, alpha=0.7)

        # Diagonal line
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())
        plt.plot([min_val, max_val], [min_val, max_val], "--")

        plt.xlabel("DFT Total Energy (eV)")
        plt.ylabel("Predicted Total Energy (eV)")
        plt.title("Parity Plot")

        # ===== MAE inside box =====
        plt.text(
            0.05, 0.95,
            f"MAE = {mae:.3f} eV",
            transform=plt.gca().transAxes,
            verticalalignment="top",
            bbox=dict(boxstyle="round", facecolor="white", alpha=0.8)
        )

        plt.tight_layout()

        # Save if requested
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")

        plt.show()

        return mae
