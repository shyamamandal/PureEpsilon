import math

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

from PureEpsilon.data_loaders import (
    SurfaceEnergyLoader,
    PredictedSurfaceEnergyLoader,
)


class SurfaceEnergyPerMetalVisualizer:
    """
    Per-metal-MAE counterpart of PureEpsilon's SurfaceEnergyVisualizer. The scatter,
    colors, axes, parity line and legend are identical -- the only difference is that
    the in-plot text box lists the MAE (meV/Å²) for each individual metal instead of a
    single overall MAE value. The overall MAE is still returned by plot_parity /
    compute_mae, matching the original visualizer.
    """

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
    # Per-metal MAE, in meV/Å²
    # =========================
    def _per_metal_mae(self):
        """
        Returns a plain dict {metal: MAE_meV_per_A2}, preserving the order of
        self.metals. Kept as a separate method (rather than folded into
        plot_parity) so it can also be called independently, e.g. for a
        results table or a log file.
        """
        per_metal = {}
        for metal in self.metals:
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            true_vals = np.array(true_data["surface_energy"])
            pred_vals = np.array(pred_data["predicted_surface_energy"])

            per_metal[metal] = np.mean(np.abs(true_vals - pred_vals))

        return per_metal

    # =========================
    # Compute overall MAE (meV/Å²)
    # =========================
    def compute_mae(self):
        all_true, all_pred = self._collect_all_data()
        return np.mean(np.abs(all_true - all_pred))

    # =========================
    # Publication-Style Parity Plot (per-metal MAE box)
    # =========================
    def plot_parity(self, save_path=None, axis_limits=None, mae_box_ncols=None):
        """
        Parameters
        ----------
        save_path : str, optional
            Path to save the figure.
        axis_limits : (float, float), optional
            Explicit (min, max) for both axes, in meV/Å².
        mae_box_ncols : int, optional
            Number of columns for the per-metal MAE breakdown inside the text box.
            If None, this follows the same tiering as the legend (<=8 metals -> 1
            column, <=16 -> 2, >16 -> 3), so the box scales the same way the legend
            already does and stays readable regardless of how many metals are plotted.
        """

        # -------------------------
        # Metal colors (fixed) -- identical to SurfaceEnergyVisualizer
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
        # Styling -- identical rcParams
        # -------------------------
        plt.rcParams.update({
            "font.family": "sans-serif",
            "font.size": 10,
            "axes.labelsize": 12,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "figure.dpi": 300
        })

        fig, ax = plt.subplots(figsize=(6, 6))

        all_true, all_pred = [], []
        per_metal_mae = {}

        # -------------------------
        # Scatter per metal, and per-metal MAE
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

            # meV/Å² MAE for this metal alone, computed here (rather than calling
            # _per_metal_mae separately) so the loaders are only hit once per metal
            # per plot call.
            per_metal_mae[metal] = np.mean(np.abs(true_vals - pred_vals))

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
        # Overall MAE (still returned)
        # -------------------------
        mae = np.mean(np.abs(all_true - all_pred))

        # -------------------------
        # Axis limits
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
        # MAE box: per-metal breakdown (meV/Å²)
        # -------------------------
        n_metals = len(self.metals)

        # Reuse the same tiering as the legend below, so the breakdown box widens
        # into more columns exactly when the legend does.
        if mae_box_ncols is None:
            if n_metals <= 8:
                mae_box_ncols = 1
            elif n_metals <= 16:
                mae_box_ncols = 2
            else:
                mae_box_ncols = 3

        # Kept in self.metals order (no re-sorting by MAE).
        metal_lines = [f"{m}: {per_metal_mae[m]:.2f}" for m in self.metals]

        n_lines = len(metal_lines)
        n_rows = math.ceil(n_lines / mae_box_ncols)
        columns = [
            metal_lines[i * n_rows:(i + 1) * n_rows] for i in range(mae_box_ncols)
        ]
        for col in columns:
            col.extend([""] * (n_rows - len(col)))

        col_width = max(len(s) for s in metal_lines) + 3
        breakdown_lines = [
            "".join(col[r].ljust(col_width) for col in columns) for r in range(n_rows)
        ]

        header = "MAE in meV/Å²"
        separator = "-" * min(len(header), col_width * mae_box_ncols)
        mae_box_text = header + "\n" + separator + "\n" + "\n".join(breakdown_lines)

        ax.text(
            0.05,
            0.95,
            mae_box_text,
            transform=ax.transAxes,
            verticalalignment="top",
            fontsize=9 if n_metals <= 8 else (8 if n_metals <= 16 else 7),
            family="monospace",
            bbox=dict(
                boxstyle="round,pad=0.4",
                facecolor="white",
                edgecolor="black",
                alpha=0.9
            )
        )

        # -------------------------
        # Legend (adaptive) -- identical thresholds
        # -------------------------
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

    viz = SurfaceEnergyPerMetalVisualizer(
        metals=["Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu"]
    )

    mae = viz.plot_parity("surface_energy_parity_per_metal.pdf")

    print(f"Overall MAE: {mae:.4f} meV/Å²")
