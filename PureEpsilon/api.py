from .visualization.epsilon_plot import scatter_epsilon
from .visualization.multi_epsilon_plot import scatter_epsilon_multi
from .data_loaders import EpsilonDataLoader


def plot(plot_type, metal=None, metals=None, save_path=None, **kwargs):

    # -------------------------------------------------
    # SINGLE METAL EPSILON (UNCHANGED)
    # -------------------------------------------------
    if plot_type == "epsilon":
        loader = EpsilonDataLoader()
        data = loader.load(metal)

        # convert to dict format expected by plotting
        plot_data = dict(zip(data["hkl"], data["epsilon"]))

        return scatter_epsilon(
            data=plot_data,
            metal=metal,
            save_path=save_path
        )

    # -------------------------------------------------
    # MULTI-METAL EPSILON (NEW + ALL METALS SUPPORT)
    # -------------------------------------------------
    if plot_type == "epsilon_multi":

        loader = EpsilonDataLoader()

        # allow "all metals" shortcut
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
    # UNKNOWN PLOT TYPE
    # -------------------------------------------------
    raise ValueError(f"Unknown plot type: {plot_type}")
