from .visualization.epsilon_plot import scatter_epsilon
import PureEpsilon  # or internal data module if you refactor later

def plot(metal, save_path=None):
    """
    One-line user API:
    PureEpsilon.plot("Ti")
    """

    # Step 1: get data (currently from show or internal dict)
    data = PureEpsilon.get_epsilon_data(metal)

    # Step 2: call visualization
    scatter_epsilon(
        data=data,
        metal=metal,
        save_path=save_path
    )
