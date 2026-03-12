from .data_loaders import SurfaceEnergyLoader

# create a single loader instance
_surface_loader = SurfaceEnergyLoader()


def load_surface_energy(metal):
    """
    Load surface energy data for a given metal.

    Example
    -------
    >>> import pureepsilon
    >>> data = pureepsilon.load_surface_energy("Pt")
    """
    return _surface_loader.load(metal)


def available_metals():
    """
    List metals for which surface energy data is available.
    """
    return _surface_loader.list_metals()
