from .data_loaders import SurfaceEnergyLoader, AbsoluteSEErrorLoader, AbsoluteSENormalizedErrorLoader, EpsilonDataLoader, PredictedSurfaceEnergyLoader, SurfaceEnergyPredictedAllSurfacesLoader, TotalEnergyLoader, PredictedTotalEnergyLoader, TotalEnergyPredictedAllSurfacesLoader

# Initialize loaders
_surface_loader = SurfaceEnergyLoader()
_abs_error_loader = AbsoluteSEErrorLoader()
_norm_abs_error_loader = AbsoluteSENormalizedErrorLoader()
_epsilon_loader = EpsilonDataLoader()
_predicted_surface_loader = PredictedSurfaceEnergyLoader()
_surface_predicted_all_loader = SurfaceEnergyPredictedAllSurfacesLoader()
_total_energy_loader = TotalEnergyLoader()
_predicted_total_energy_loader = PredictedTotalEnergyLoader()
_total_energy_predicted_all_loader = TotalEnergyPredictedAllSurfacesLoader()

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


# -------- Normalized Absolute total energy error functions --------
def load_normalized_absolute_SE_error(metal):
    return _norm_abs_error_loader.load(metal)


def available_metals_normalized_absolute_SE_error():
    return _norm_abs_error_loader.list_metals()


def show_normalized_absolute_SE_error(metal):
    data = _norm_abs_error_loader.load(metal)
    hkl = data["hkl"]
    error = data["normalized_absolute_SE_error"]

    print(f"{'Surface':<10} {'|Normalized total energy Error| (per atom in meV)':>35}")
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


# -------- Predicted Surface energy functions --------

def load_predicted_surface_energy(metal):
    return _predicted_surface_loader.load(metal)


def available_metals_predicted_surface_energy():
    return _predicted_surface_loader.list_metals()


def show_predicted_surface_energy(metal):
    data = _predicted_surface_loader.load(metal)
    hkl = data["hkl"]
    energy = data["predicted_surface_energy"]

    print(f"{'Surface':<10} {'Predicted Surface Energy (meV/Å²)':>30}")
    print("-" * 42)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>30.6f}")


# -------- Predicted Surface Energy (All Surfaces) --------

def load_surface_energy_predicted_all_surfaces(metal):
    return _surface_predicted_all_loader.load(metal)


def available_metals_surface_energy_predicted_all_surfaces():
    return _surface_predicted_all_loader.list_metals()


def show_surface_energy_predicted_all_surfaces(metal):

    data = _surface_predicted_all_loader.load(metal)

    hkl = data["hkl"]
    energy = data["surface_energy_predicted_all_surfaces"]

    print(f"{'Surface':<10} {'Predicted Surface Energy (meV/Å²)':>35}")
    print("-" * 47)

    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>35.6f}")


# -------- Total Energy in eV --------
def load_total_energy(metal):
    return _total_energy_loader.load(metal)


def available_metals_total_energy():
    return _total_energy_loader.list_metals()


def show_total_energy(metal):
    data = _total_energy_loader.load(metal)
    hkl = data["hkl"]
    energy = data["total_energy"]

    print(f"{'Surface':<10} {'Total Energy (eV)':>20}")
    print("-" * 32)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>20.6f}")


# -------- Predicted Total Energy --------
def load_predicted_total_energy(metal):
    return _predicted_total_energy_loader.load(metal)


def available_metals_predicted_total_energy():
    return _predicted_total_energy_loader.list_metals()


def show_predicted_total_energy(metal):
    data = _predicted_total_energy_loader.load(metal)
    hkl = data["hkl"]
    energy = data["predicted_total_energy"]

    print(f"{'Surface':<10} {'Predicted Total Energy (eV)':>30}")
    print("-" * 42)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>30.6f}")


# -------- Predicted Total Energy (All Surfaces) --------
def load_total_energy_predicted_all_surfaces(metal):
    return _total_energy_predicted_all_loader.load(metal)


def available_metals_total_energy_predicted_all_surfaces():
    return _total_energy_predicted_all_loader.list_metals()


def show_total_energy_predicted_all_surfaces(metal):
    data = _total_energy_predicted_all_loader.load(metal)
    hkl = data["hkl"]
    energy = data["total_energy_predicted_all_surfaces"]

    print(f"{'Surface':<10} {'Predicted Total Energy (eV)':>35}")
    print("-" * 47)
    for s, e in zip(hkl, energy):
        print(f"{s:<10} {e:>35.6f}")
