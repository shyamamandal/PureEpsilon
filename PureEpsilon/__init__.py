import numpy as np
from .data_loaders import SurfaceEnergyLoader, AbsoluteSEErrorLoader, AbsoluteSENormalizedErrorLoader, EpsilonDataLoader, PredictedSurfaceEnergyLoader, SurfaceEnergyPredictedAllSurfacesLoader, TotalEnergyLoader, PredictedTotalEnergyLoader, TotalEnergyPredictedAllSurfacesLoader, BoundMAELoader
from .wulff import generate_wulff_shape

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
_bounds_loader = BoundMAELoader()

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



# -------- Bounds / MAE functions --------
def load_bounds(metal):
    """Load all lower_bound, upper_bound, and MAE for a given metal."""
    return _bounds_loader.load(metal)


def available_metals_bounds():
    """List metals that have bound MAE data."""
    return _bounds_loader.list_metals()


def show_bounds(metal):
    """Display the bound MAE data in a table format."""
    data = _bounds_loader.load(metal)
    lower = data["lower_bound"]
    upper = data["upper_bound"]
    mae = data["mae"]

    print(f"{'Lower Bound':<15} {'Upper Bound':<15} {'MAE':>10}")
    print("-" * 42)
    for l, u, m in zip(lower, upper, mae):
        print(f"{l:<15} {u:<15} {m:>10.6f}")


def load_min_mae(metal):
    """Return the (lower_bound, upper_bound) pair with minimum MAE."""
    return _bounds_loader.get_min_mae(metal)


def show_min_mae(metal):
    """Display the minimum MAE and corresponding bounds."""
    best = _bounds_loader.get_min_mae(metal)
    print(f"Metal: {best['metal']}")
    print(f"Lower Bound: {best['lower_bound']}")
    print(f"Upper Bound: {best['upper_bound']}")
    print(f"Minimum MAE: {best['mae']:.6f}")

# --- Import the POSCARManager class ---
from PureEpsilon.poscar_visualizer import POSCARManager

# Create internal instance (like you do for loaders)
_poscar_mgr = POSCARManager(subfolder="POSCAR_files")


# -------------------------------
# 📦 POSCAR API
# -------------------------------

def available_metals_poscar(subfolder="POSCAR_files"):
    """
    List all metals available in the POSCAR folder.
    """
    mgr = POSCARManager(subfolder=subfolder)
    return sorted([p.name for p in mgr.base_path.iterdir() if p.is_dir()])


def visualize_poscar(metal, hkl=None, subfolder="POSCAR_files"):
    """
    Visualize POSCAR files.
    - hkl=None → visualize bulk
    - hkl="111" → visualize POSCAR_111
    """
    mgr = POSCARManager(subfolder=subfolder)
    if hkl is None:
        mgr.visualize_bulk(metal)
    else:
        mgr.visualize_facet(metal, hkl)


def visualize_all_poscars(metal, subfolder="POSCAR_files"):
    """
    Visualize all POSCARs of the metal (bulk + all facets)
    """
    mgr = POSCARManager(subfolder=subfolder)
    mgr.visualize_all(metal)


def copy_poscar(metal, hkl=None, destination=".", subfolder="POSCAR_files"):
    """
    Copy POSCAR to a specific directory.
    - hkl=None → bulk
    - hkl="111" → POSCAR_111
    """
    mgr = POSCARManager(subfolder=subfolder)
    mgr.copy_poscar(metal, hkl, destination)


def create_job_structure(metal, hkls=None, include_bulk=True, subfolder="POSCAR_files"):
    """
    Create organized directory structure for submitting jobs (bulk + selected facets)
    """
    mgr = POSCARManager(subfolder=subfolder)
    mgr.create_job_structure(metal, hkls, include_bulk)


def create_job_structure_epsilon(metal, subfolder="POSCAR_files"):
    """
    Create organized directory structure for submitting jobs (only whitelisted POSCARs for epsilon)
    """
    mgr = POSCARManager(subfolder=subfolder)
    mgr.create_job_structure_epsilon(metal)

