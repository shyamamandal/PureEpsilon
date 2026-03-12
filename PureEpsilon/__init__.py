from .data_loaders import SurfaceEnergyLoader, AbsoluteSEErrorLoader

# ------------------- Loader instances -------------------
_surface_loader = SurfaceEnergyLoader()
_abs_error_loader = AbsoluteSEErrorLoader()


# ------------------- Surface Energy -------------------
def load_surface_energy(metal):
    """
    Load surface energy data for a given metal.

    Returns a dictionary:
    {
        'metal': metal symbol,
        'hkl': list of surfaces,
        'surface_energy': np.array of surface energies
    }
    """
    return _surface_loader.load(metal)


def available_metals_surface_energy():
    """List metals for which Surface Energy data is available"""
    return _surface_loader.list_metals()


def show_surface_energy(metal):
    """
    Pretty print surface energy data for a given metal.

    Output:
    Surface   Surface Energy (meV/Å²)
    """
    data = _surface_loader.load(metal)
    hkl = data["hkl"]
    energy = data["surface_energy"]

    print(f"{'Surface':<10} {'Surface Energy (meV/Å²)':>25}")
    print("-"*37)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>25.6f}")


# ------------------- Absolute SE Error -------------------
def load_absolute_SE_error(metal):
    """
    Load Absolute Surface Energy error for a given metal.

    Returns a dictionary:
    {
        'metal': metal symbol,
        'hkl': list of surfaces,
        'absolute_SE_error': np.array of errors
    }
    """
    return _abs_error_loader.load(metal)


def available_metals_absolute_SE_error():
    """List metals for which Absolute SE Error data is available"""
    return _abs_error_loader.list_metals()


def show_absolute_SE_error(metal):
    """
    Pretty print Absolute Surface Energy Error for a given metal.

    Output:
    Surface   |SE_DFT - SE_predicted| (meV/Å²)
    """
    data = _abs_error_loader.load(metal)
    hkl = data["hkl"]
    error = data["absolute_SE_error"]

    print(f"{'Surface':<10} {'|SE_DFT - SE_predicted| (meV/Å²)':>35}")
    print("-"*47)
    for s, e in zip(hkl, error):
        print(f"{s:<10} {e:>35.6f}")
