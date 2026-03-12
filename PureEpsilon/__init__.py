from .data_loaders import SurfaceEnergyLoader
import numpy as np

# create a single loader instance
_surface_loader = SurfaceEnergyLoader()


def load_surface_energy(metal):
    """
    Load surface energy data for a given metal.

    Returns a dictionary:
    {
        'metal': metal symbol,
        'hkl': list of surfaces,
        'surface_energy': np.array of surface energies
    }

    Example:
    >>> import PureEpsilon
    >>> data = PureEpsilon.load_surface_energy("Pt")
    """
    return _surface_loader.load(metal)


def available_metals():
    """
    List metals for which surface energy data is available.

    Example:
    >>> import PureEpsilon
    >>> PureEpsilon.available_metals()
    """
    return _surface_loader.list_metals()


def show_surface_energy(metal):
    """
    Pretty print surface energy data for a given metal.

    Displays a table like:
    Surface   Surface Energy (meV/Å²)

    Example:
    >>> import PureEpsilon
    >>> PureEpsilon.show_surface_energy("Pt")
    """
    data = _surface_loader.load(metal)
    hkl = data["hkl"]
    energy = data["surface_energy"]

    # Header
    print(f"{'Surface':<10} {'Surface Energy (meV/Å²)':>25}")
    print("-" * 37)

    # Rows
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>25.6f}")
