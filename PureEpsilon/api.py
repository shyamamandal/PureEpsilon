from .visualization.epsilon_plot import scatter_epsilon
from .data_loaders import EpsilonDataLoader


def plot(plot_type, metal, save_path=None, **kwargs):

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

    raise ValueError(f"Unknown plot type: {plot_type}")
