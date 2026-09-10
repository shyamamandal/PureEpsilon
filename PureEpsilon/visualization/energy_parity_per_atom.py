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
    same metal_colors, same rcParams and axes styling, same legend logic —
    the only difference is total energies are divided by ATOM_COUNTS[hkl]
    before plotting, and axis labels/units are updated accordingly.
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
    # Compute MAE (per atom)
    # =========================
    def compute_mae(self):
        all_true, all_pred = self._collect_all_data()
        return np.mean(np.abs(all_true - all_pred))

    # =========================
    # Publication-Style Parity Plot (per atom)
    # =========================
    def plot_parity(self, save_path=None, axis_limits=None):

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

        # -------------------------
        # Scatter per metal (per-atom values)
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

        mae = np.mean(np.abs(all_true - all_pred))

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
        # Labels (units updated to per-atom)
        # -------------------------
        ax.set_xlabel("DFT Calculated Energy (eV/atom)", fontsize=12)
        ax.set_ylabel("Model Predicted Energy (eV/atom)", fontsize=12)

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
            f"MAE = {mae:.3f} eV/atom",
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
        # Legend (adaptive) -- identical thresholds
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
        ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.5)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=600, bbox_inches="tight")

        fig.subplots_adjust(bottom=0.15, left=0.15)
        plt.show()

        return mae


# =========================
# Example usage
# =========================
if __name__ == "__main__":
    viz = EnergyPerAtomVisualizer(metals=["Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu"])
    mae = viz.plot_parity("parity_per_atom.pdf")
    print(f"MAE (per atom): {mae:.4f} eV/atom")
