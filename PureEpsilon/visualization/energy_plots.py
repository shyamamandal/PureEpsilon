import numpy as np
import matplotlib.pyplot as plt
from collections import defaultdict

from PureEpsilon.data_loaders import (
    TotalEnergyLoader,
    PredictedTotalEnergyLoader,
)


class EnergyVisualizer:
    def __init__(self):
        self.true_loader = TotalEnergyLoader()
        self.pred_loader = PredictedTotalEnergyLoader()

        self.metals = sorted(
            set(self.true_loader.list_metals())
            & set(self.pred_loader.list_metals())
        )

    # =========================
    # Internal helper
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
    # Metrics
    # =========================
    def compute_metrics(self):
        all_true, all_pred = self._collect_all_data()

        mae = np.mean(np.abs(all_true - all_pred))
        rmse = np.sqrt(np.mean((all_true - all_pred) ** 2))

        return {"MAE": mae, "RMSE": rmse}

    # =========================
    # Parity Plot
    # =========================
    def plot_parity(self, show_mae=True):
        all_true, all_pred = self._collect_all_data()

        plt.figure(figsize=(6, 6))
        plt.scatter(all_true, all_pred, alpha=0.7)

        # diagonal
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())
        plt.plot([min_val, max_val], [min_val, max_val], "--")

        plt.xlabel("DFT Total Energy (eV)")
        plt.ylabel("Predicted Total Energy (eV)")
        plt.title("Parity Plot")

        if show_mae:
            mae = np.mean(np.abs(all_true - all_pred))
            plt.text(
                0.05, 0.95,
                f"MAE = {mae:.3f} eV",
                transform=plt.gca().transAxes,
                verticalalignment="top"
            )

        plt.tight_layout()
        plt.show()

    # =========================
    # MAE per metal
    # =========================
    def plot_mae_per_metal(self):
        mae_values = []

        for metal in self.metals:
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            error = np.abs(
                pred_data["predicted_total_energy"]
                - true_data["total_energy"]
            )

            mae_values.append(np.mean(error))

        plt.figure(figsize=(6, 4))
        plt.bar(self.metals, mae_values)

        plt.xlabel("Metal")
        plt.ylabel("MAE (eV)")
        plt.title("MAE per Metal")

        plt.tight_layout()
        plt.show()

    # =========================
    # MAE per HKL
    # =========================
    def plot_mae_per_hkl(self):
        hkl_errors = defaultdict(list)

        for metal in self.metals:
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            for h, t, p in zip(
                true_data["hkl"],
                true_data["total_energy"],
                pred_data["predicted_total_energy"],
            ):
                hkl_errors[h].append(abs(p - t))

        hkls = sorted(hkl_errors.keys())
        mae_values = [np.mean(hkl_errors[h]) for h in hkls]

        plt.figure(figsize=(7, 4))
        plt.bar(hkls, mae_values)

        plt.xticks(rotation=45)
        plt.xlabel("Surface (hkl)")
        plt.ylabel("MAE (eV)")
        plt.title("MAE per Surface")

        plt.tight_layout()
        plt.show()
