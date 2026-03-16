from .data_loaders import SurfaceEnergyLoader, AbsoluteSEErrorLoader, AbsoluteSENormalizedErrorLoader, EpsilonDataLoader

# Initialize loaders
_surface_loader = SurfaceEnergyLoader()
_abs_error_loader = AbsoluteSEErrorLoader()
_norm_abs_error_loader = AbsoluteSENormalizedErrorLoader()
_epsilon_loader = EpsilonDataLoader()


# -------- Surface energy functions --------
def load_surface_energy(metal):
    return _surface_loader.load(metal)


def available_metals_surface_energy():
    return _surface_loader.list_metals()


def show_surface_energy(metal):
    data = _surface_loader.load(metal)
    hkl = data["hkl"]
    energy = data["surface_energy"]

    print(f"{'Surface':<10} {'Surface Energy (meV/Å²)':>25}")
    print("-" * 37)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>25.6f}")


# -------- Absolute SE error functions --------
def load_absolute_SE_error(metal):
    return _abs_error_loader.load(metal)


def available_metals_absolute_SE_error():
    return _abs_error_loader.list_metals()


def show_absolute_SE_error(metal):
    data = _abs_error_loader.load(metal)
    hkl = data["hkl"]
    error = data["absolute_SE_error"]

    print(f"{'Surface':<10} {'|SE_DFT - SE_predicted| (meV/Å²)':>35}")
    print("-" * 47)
    for s, e in zip(hkl, error):
        print(f"{s:<10} {e:>35.6f}")


# -------- Normalized Absolute SE error functions --------
def load_normalized_absolute_SE_error(metal):
    return _norm_abs_error_loader.load(metal)


def available_metals_normalized_absolute_SE_error():
    return _norm_abs_error_loader.list_metals()


def show_normalized_absolute_SE_error(metal):
    data = _norm_abs_error_loader.load(metal)
    hkl = data["hkl"]
    error = data["normalized_absolute_SE_error"]

    print(f"{'Surface':<10} {'|Normalized total energy Error| (per atom meV/Å²)':>35}")
    print("-" * 47)
    for s, e in zip(hkl, error):
        print(f"{s:<10} {e:>35.6f}")


# -------- Epsilon data show functions --------
def load_epsilon(metal):
    return _epsilon_loader.load(metal)


def available_metals_epsilon():
    return _epsilon_loader.list_metals()


def show_epsilon(metal):
    data = _epsilon_loader.load(metal)
    hkl = data["hkl"]
    epsilon = data["epsilon"]

    print(f"{'Surface':<10} {'Epsilon Value':>20}")
    print("-" * 32)
    for s, e in zip(hkl, epsilon):
        print(f"{s:<10} {e:>20.6f}")
