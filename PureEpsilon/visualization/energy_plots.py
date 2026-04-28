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

        # All available metals
        all_metals = sorted(
            set(self.true_loader.list_metals()) &
            set(self.pred_loader.list_metals())
        )

        # -------------------------
        # Handle user input
        # -------------------------
        if metals is None:
            self.metals = all_metals

        elif isinstance(metals, str):
            if metals == "all":
                self.metals = all_metals
            else:
                self.metals = [metals]

        elif isinstance(metals, (list, tuple)):
            self.metals = list(metals)

        else:
            raise TypeError("metals must be None, string, or list")

        # -------------------------
        # Validate metals
        # -------------------------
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
    # Parity Plot
    # =========================
    def plot_parity(self, save_path=None):
        all_true, all_pred = self._collect_all_data()

        # Compute MAE
        mae = np.mean(np.abs(all_true - all_pred))

        # -------------------------
        # Plot
        # -------------------------
        plt.figure(figsize=(6, 6))
        plt.scatter(all_true, all_pred, alpha=0.7)

        # Diagonal line
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())
        plt.plot([min_val, max_val], [min_val, max_val], "--")

        plt.xlabel("DFT Total Energy (eV)")
        plt.ylabel("Predicted Total Energy (eV)")
        plt.title("Parity Plot")

        # MAE inside box
        plt.text(
            0.05, 0.95,
            f"MAE = {mae:.3f} eV",
            transform=plt.gca().transAxes,
            verticalalignment="top",
            bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
        )

        plt.tight_layout()

        # Save if requested
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")

        plt.show()

        return mae
