"""
Public API for PureEpsilon plotting system.

Usage:
    import PureEpsilon
    PureEpsilon.plot("epsilon", "Ti")
"""

from .core.data import get_epsilon_data

# Import plotting functions (add more later easily)
from .visualization.epsilon_plot import scatter_epsilon


# -------------------------------------------------
# Registry of available plots (EXTEND THIS ONLY)
# -------------------------------------------------
PLOT_REGISTRY = {
    "epsilon": {
        "func": scatter_epsilon,
        "data_func": get_epsilon_data,
        "description": "Surface coordination vs epsilon"
    },

    # Future examples (placeholders)
    # "energy_vs_size": {
    #     "func": plot_energy_vs_size,
    #     "data_func": get_energy_size_data,
    #     "description": "Energy vs nanoparticle size"
    # },
}


# -------------------------------------------------
# Public API
# -------------------------------------------------
def plot(plot_type, metal, save_path=None, **kwargs):
    """
    Universal plotting interface.

    Parameters
    ----------
    plot_type : str
        Type of plot (e.g. "epsilon")
    metal : str
        Metal symbol (e.g. "Ti")
    save_path : str, optional
        Path to save figure
    **kwargs :
        Extra args passed to plotting function
    """

    if plot_type not in PLOT_REGISTRY:
        available = list(PLOT_REGISTRY.keys())
        raise ValueError(
            f"Unknown plot_type='{plot_type}'. "
            f"Available types: {available}"
        )

    entry = PLOT_REGISTRY[plot_type]

    # Step 1: get data
    data = entry["data_func"](metal)

    # Step 2: call plot function
    return entry["func"](
        data=data,
        metal=metal,
        save_path=save_path,
        **kwargs
    )


# -------------------------------------------------
# Optional helper: list available plots
# -------------------------------------------------
def available_plots():
    """
    Returns list of available plot types.
    """
    return {
        k: v["description"] for k, v in PLOT_REGISTRY.items()
    }
