from .visualization.epsilon_plot import scatter_epsilon
from .visualization.multi_epsilon_plot import scatter_epsilon_multi
from .data_loaders import EpsilonDataLoader


def plot(plot_type, metal=None, metals=None, save_path=None, **kwargs):

    # -------------------------
    # Single metal (UNCHANGED)
    # -------------------------
    if plot_type == "epsilon":
        loader = EpsilonDataLoader()
        data = loader.load(metal)

        plot_data = dict(zip(data["hkl"], data["epsilon"]))

        return scatter_epsilon(
            data=plot_data,
            metal=metal,
            save_path=save_path
        )

    # -------------------------
    # Multi-metal (NEW)
    # -------------------------
    if plot_type == "epsilon_multi":

        if metals is None or len(metals) == 0:
            raise ValueError("Provide a list of metals for epsilon_multi plot")

        loader = EpsilonDataLoader()

        data_dict = {}
        for m in metals:
            data = loader.load(m)
            plot_data = dict(zip(data["hkl"], data["epsilon"]))
            data_dict[m] = plot_data

        return scatter_epsilon_multi(
            data_dict=data_dict,
            save_path=save_path
        )

    # -------------------------
    # Unknown
    # -------------------------
    raise ValueError(f"Unknown plot type: {plot_type}")
