import math

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

from PureEpsilon.data_loaders import (
    TotalEnergyLoader,
    PredictedTotalEnergyLoader,
)

# ---------------------------------------------------------------------------
# Fixed mapping: facet label (hkl) -> number of metal atoms in that slab/bulk model
# ---------------------------------------------------------------------------
ATOM_COUNTS = {
    "100": 63,
    "100_4": 69,
    "110": 63,
    "111": 63,
    "111_5": 128,
    "210": 48,
    "211": 63,
    "221": 160,
    "310": 120,
    "311": 72,
    "320": 120,
    "bulk": 108,
}


class EnergyPerAtomVisualizer:
    """
    Per-atom counterpart of PureEpsilon's EnergyVisualizer. Same data loaders,
    same metal_colors, same rcParams and axes styling, same legend logic --
    the only differences are:
      1. Total energies are divided by ATOM_COUNTS[hkl] before plotting, and
         axis labels/units are updated accordingly.
      2. MAE is reported in meV/atom (rather than eV/atom), and the in-plot
         text box also lists the MAE for each individual metal.
    """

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
    # Per-atom conversion helper
    # =========================
    @staticmethod
    def _to_per_atom(hkl_list, energy_array):
        """
        Divide each energy by the atom count for its facet.
        Raises if a facet in hkl_list has no entry in ATOM_COUNTS, rather
        than silently mis-dividing or dropping data.
        """
        missing = set(hkl_list) - set(ATOM_COUNTS)
        if missing:
            raise KeyError(f"No atom count defined for facet(s): {missing}")

        n_atoms = np.array([ATOM_COUNTS[h] for h in hkl_list])
        return np.asarray(energy_array) / n_atoms

    # =========================
    # Collect data (per atom)
    # =========================
    def _collect_all_data(self):
        all_true, all_pred = [], []

        for metal in self.metals:
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            hkl = true_data["hkl"]
            true_per_atom = self._to_per_atom(hkl, true_data["total_energy"])
            pred_per_atom = self._to_per_atom(hkl, pred_data["predicted_total_energy"])

            all_true.extend(true_per_atom)
            all_pred.extend(pred_per_atom)

        return np.array(all_true), np.array(all_pred)

    # =========================
    # Per-metal MAE, in meV/atom
    # =========================
    def _per_metal_mae_mev(self):
        """
        Returns an OrderedDict-like plain dict {metal: MAE_meV_per_atom},
        preserving the order of self.metals. Kept as a separate method
        (rather than folded into plot_parity) so it can also be called
        independently, e.g. for a results table or a log file.
        """
        per_metal = {}
        for metal in self.metals:
            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            hkl = true_data["hkl"]
            true_vals = self._to_per_atom(hkl, true_data["total_energy"])
            pred_vals = self._to_per_atom(hkl, pred_data["predicted_total_energy"])

            mae_ev = np.mean(np.abs(true_vals - pred_vals))
            per_metal[metal] = mae_ev * 1000.0  # eV -> meV

        return per_metal

    # =========================
    # Compute overall MAE (meV/atom)
    # =========================
    def compute_mae(self):
        """
        Returns the overall MAE in meV/atom (unit changed from the previous
        eV/atom version, since meV is the more natural scale for per-atom
        DFT vs. predicted-energy errors, which are typically a few to a few
        tens of meV).
        """
        all_true, all_pred = self._collect_all_data()
        return np.mean(np.abs(all_true - all_pred)) * 1000.0

    # =========================
    # Publication-Style Parity Plot (per atom, meV MAE)
    # =========================
    def plot_parity(self, save_path=None, axis_limits=None, mae_box_ncols=None):
        """
        Parameters
        ----------
        save_path : str, optional
            Path to save the figure.
        axis_limits : (float, float), optional
            Explicit (min, max) for both axes, in eV/atom (unchanged, since
            the scatter itself is still plotted in eV/atom -- only the MAE
            annotation is converted to meV).
        mae_box_ncols : int, optional
            Number of columns to use for the per-metal MAE breakdown inside
            the text box. If None, this follows the same tiering as the
            legend (<=8 metals -> 1 column, <=16 -> 2, >16 -> 3), so the
            box scales the same way the legend already does and stays
            readable regardless of how many metals are plotted.
        """

        # -------------------------
        # Metal colors (fixed) -- identical to EnergyVisualizer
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
        # Styling (publication scale) -- identical rcParams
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
        per_metal_mae_mev = {}

        # -------------------------
        # Scatter per metal (per-atom values), and per-metal MAE
        # -------------------------
        for metal in self.metals:

            true_data = self.true_loader.load(metal)
            pred_data = self.pred_loader.load(metal)

            if true_data["hkl"] != pred_data["hkl"]:
                raise ValueError(f"HKL mismatch for {metal}")

            hkl = true_data["hkl"]
            true_vals = self._to_per_atom(hkl, true_data["total_energy"])
            pred_vals = self._to_per_atom(hkl, pred_data["predicted_total_energy"])

            all_true.extend(true_vals)
            all_pred.extend(pred_vals)

            # meV/atom MAE for this metal alone, computed here (rather than
            # calling _per_metal_mae_mev separately) so the loaders are only
            # hit once per metal per plot call.
            per_metal_mae_mev[metal] = np.mean(np.abs(true_vals - pred_vals)) * 1000.0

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

        mae_mev = np.mean(np.abs(all_true - all_pred)) * 1000.0

        # -------------------------
        # Parity line
        # -------------------------
        min_val = min(all_true.min(), all_pred.min())
        max_val = max(all_true.max(), all_pred.max())

        # Padding scaled down from the original's fixed 50 eV, since
        # per-atom energies span a much smaller numeric range (~5-15 eV
        # instead of hundreds/thousands of eV for totals).
        span = max_val - min_val
        padding = max(0.05 * span, 0.1)
        min_val -= padding
        max_val += padding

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
        # Axis limits + square grid
        # -------------------------
        if axis_limits is not None:
            min_val, max_val = axis_limits

        ax.set_xlim(min_val, max_val)
        ax.set_ylim(min_val, max_val)

        span = max_val - min_val
        # Tick step rounded to a sensible decimal for eV/atom scale
        # (the original rounds to nearest 100, which only makes sense
        # for total energies in the hundreds/thousands of eV).
        raw_step = span / 5
        if raw_step >= 1:
            tick_step = round(raw_step, 0) or 1
        else:
            tick_step = round(raw_step, 1) or 0.1

        ax.xaxis.set_major_locator(MultipleLocator(tick_step))
        ax.yaxis.set_major_locator(MultipleLocator(tick_step))

        # -------------------------
        # Labels (axes stay in eV/atom; only the MAE annotation is in meV)
        # -------------------------
        ax.set_xlabel("DFT Calculated Energy (eV/atom)", fontsize=11)
        ax.set_ylabel("Model Predicted Energy (eV/atom)", fontsize=11)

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
        # MAE box: per-metal breakdown, labeled with units (meV/atom)
        # -------------------------
        n_metals = len(self.metals)

        # Reuse the same tiering as the legend below, so the breakdown box
        # widens into more columns exactly when the legend does, keeping
        # both elements visually consistent as metal count grows.
        if mae_box_ncols is None:
            if n_metals <= 8:
                mae_box_ncols = 1
            elif n_metals <= 16:
                mae_box_ncols = 2
            else:
                mae_box_ncols = 3

        # Kept in self.metals order (no re-sorting by MAE), so the list
        # matches whatever order the metals were requested/listed in.
        metal_lines = [f"{m}: {per_metal_mae_mev[m]:.1f}" for m in self.metals]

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

        # Header states the units once, since individual lines just show
        # bare numbers (e.g. "Ti: 12.3") and would otherwise be ambiguous
        # about whether that's eV or meV.
        header = "MAE in meV"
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
        ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.5)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=600, bbox_inches="tight")

        fig.subplots_adjust(bottom=0.15, left=0.15)
        plt.show()

        return mae_mev


# =========================
# Example usage
# =========================
if __name__ == "__main__":
    viz = EnergyPerAtomVisualizer(metals=["Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu"])
    mae_mev = viz.plot_parity("parity_per_atom.pdf")
    print(f"Overall MAE (per atom): {mae_mev:.2f} meV/atom")
