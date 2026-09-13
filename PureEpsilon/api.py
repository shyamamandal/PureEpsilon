from .visualization.epsilon_plot import scatter_epsilon
from .visualization.multi_epsilon_plot import scatter_epsilon_multi
from .visualization.energy_plots import EnergyVisualizer
from .visualization.energy_parity_per_atom import EnergyPerAtomVisualizer
from .visualization.surface_energy_plots import SurfaceEnergyVisualizer
from .visualization.surface_energy_parity_per_metal import SurfaceEnergyPerMetalVisualizer
from .data_loaders import EpsilonDataLoader


def plot(plot_type, metal=None, metals=None, save_path=None, **kwargs):

    # -------------------------------------------------
    # SINGLE METAL EPSILON
    # -------------------------------------------------
    if plot_type == "epsilon":
        loader = EpsilonDataLoader()
        data = loader.load(metal)

        plot_data = dict(zip(data["hkl"], data["epsilon"]))

        return scatter_epsilon(
            data=plot_data,
            metal=metal,
            save_path=save_path
        )

    # -------------------------------------------------
    # MULTI-METAL EPSILON
    # -------------------------------------------------
    if plot_type == "epsilon_multi":
        loader = EpsilonDataLoader()

        if metals == "all":
            metals = loader.list_metals()

        if metals is None or len(metals) == 0:
            raise ValueError("Provide metals list or use metals='all'")

        data_dict = {}

        for m in metals:
            data = loader.load(m)
            plot_data = dict(zip(data["hkl"], data["epsilon"]))
            data_dict[m] = plot_data

        return scatter_epsilon_multi(
            data_dict=data_dict,
            save_path=save_path
        )

    # -------------------------------------------------
    # ENERGY PARITY
    # -------------------------------------------------
    if plot_type == "energy_parity":
        viz = EnergyVisualizer(metals=metals)
        return viz.plot_parity(save_path=save_path)

    # -------------------------------------------------
    # ENERGY MAE
    # -------------------------------------------------
    if plot_type == "energy_mae":
        viz = EnergyVisualizer(metals=metals)
        return viz.compute_mae()

    # -------------------------------------------------
    # ENERGY PARITY (PER ATOM)
    # -------------------------------------------------
    if plot_type == "energy_parity_per_atom":
        if metals is None and metal is not None:
            metals = metal

        viz = EnergyPerAtomVisualizer(metals=metals)
        return viz.plot_parity(save_path=save_path)

    # -------------------------------------------------
    # ENERGY MAE (PER ATOM)
    # -------------------------------------------------
    if plot_type == "energy_mae_per_atom":
        if metals is None and metal is not None:
            metals = metal

        viz = EnergyPerAtomVisualizer(metals=metals)
        return viz.compute_mae()

    # -------------------------------------------------
    # SURFACE ENERGY PARITY
    # -------------------------------------------------
    if plot_type == "surface_energy_parity":
        if metals is None and metal is not None:
            metals = [metal]

        viz = SurfaceEnergyVisualizer(metals=metals)
        return viz.plot_parity(save_path=save_path)

    # -------------------------------------------------
    # SURFACE ENERGY MAE
    # -------------------------------------------------
    if plot_type == "surface_energy_mae":
        if metals is None and metal is not None:
            metals = [metal]

        viz = SurfaceEnergyVisualizer(metals=metals)
        return viz.compute_mae()

    # -------------------------------------------------
    # SURFACE ENERGY PARITY (PER-METAL MAE BOX)
    # -------------------------------------------------
    if plot_type == "surface_energy_parity_per_metal":
        if metals is None and metal is not None:
            metals = metal

        viz = SurfaceEnergyPerMetalVisualizer(metals=metals)
        return viz.plot_parity(save_path=save_path)

    # -------------------------------------------------
    # UNKNOWN (MUST BE LAST)
    # -------------------------------------------------
    raise ValueError(f"Unknown plot type: {plot_type}")
