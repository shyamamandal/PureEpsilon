from .data_loaders import SurfaceEnergyLoader, AbsoluteSEErrorLoader

_surface_loader = SurfaceEnergyLoader()
_abs_error_loader = AbsoluteSEErrorLoader()


# ----------------- Surface Energy -----------------
def load_surface_energy(metal):
    return _surface_loader.load(metal)

def available_metals_surface_energy():
    return _surface_loader.list_metals()

def show_surface_energy(metal):
    data = _surface_loader.load(metal)
    hkl = data["hkl"]
    energy = data["surface_energy"]

    print(f"{'Surface':<10} {'Surface Energy (meV/Å²)':>25}")
    print("-"*37)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>25.6f}")


# ----------------- Absolute SE Error -----------------
def load_absolute_SE_error(metal):
    """
    Load Absolute SE error for a given metal.
    Returns dict with 'metal', 'hkl', 'absolute_SE_error'
    """
    return _abs_error_loader.load(metal)

def available_metals_absolute_SE_error():
    return _abs_error_loader.list_metals()

def show_absolute_SE_error(metal):
    """
    Pretty print Absolute SE error for a given metal
    """
    data = _abs_error_loader.load(metal)
    hkl = data["hkl"]
    error = data["absolute_SE_error"]

    print(f"{'Surface':<10} {'|SE_DFT - SE_predicted| (meV/Å²)':>35}")
    print("-"*47)
    for s, e in zip(hkl, error):
        print(f"{s:<10} {e:>35.6f}")
