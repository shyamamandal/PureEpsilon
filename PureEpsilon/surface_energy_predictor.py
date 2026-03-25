import os
import numpy as np
from ase.io import read
from .energy_predictor import predict_structure_energy


def get_surface_area(atoms):
    """
    Compute surface area from cell vectors (assumes slab in xy plane).
    """
    cell = atoms.get_cell()
    a = cell[0]
    b = cell[1]
    area = np.linalg.norm(np.cross(a, b))
    return area


def get_bulk_energy_per_atom(metal):
    """
    Load bulk epsilon (CN=12) energy per atom.
    Assumes CN=12 corresponds to last index in epsilon file.
    """
    epsilon_file = os.path.join(
        os.path.dirname(__file__),
        "Necessary_files",
        "Epsilon_dat",
        f"Epsilon_Cons_{metal}.dat"
    )

    if not os.path.exists(epsilon_file):
        print(f"{epsilon_file} not found for metal {metal}.")
        return None

    try:
        epsilon = np.loadtxt(epsilon_file)
        # Assuming CN=12 is last entry
        bulk_energy = epsilon[-2]
        return float(bulk_energy)
    except Exception as e:
        print(f"Failed to load bulk epsilon: {e}")
        return None


def predict_surface_energy(struct_file, save=True):
    """
    Predict surface energy for a slab structure.

    Returns
    -------
    float | None
        Surface energy (eV/Å²)
    """
    if not os.path.isfile(struct_file):
        print(f"{struct_file} not found.")
        return None

    try:
        atoms = read(struct_file)
        metal = atoms[0].symbol
        N = len(atoms)
    except Exception as e:
        print(f"Failed to read structure: {e}")
        return None

    # Step 1: Predict slab energy
    E_surface = predict_structure_energy(struct_file, save_individual=False)
    if E_surface is None:
        return None

    # Step 2: Get bulk energy per atom
    E_bulk = get_bulk_energy_per_atom(metal)
    if E_bulk is None:
        return None

    # Step 3: Compute area
    try:
        A = get_surface_area(atoms)
    except Exception as e:
        print(f"Failed to compute surface area: {e}")
        return None

    # Step 4: Surface energy formula
    try:
        gamma = (E_surface - N * E_bulk) / (2 * A)

        if save:
            fname = os.path.basename(struct_file)
            out_file = f"surface_energy_{fname}.dat"
            np.savetxt(out_file, [gamma], fmt="%.6f")

        return gamma
    except Exception as e:
        print(f"Failed to compute surface energy: {e}")
        return None


def predict_multiple_surface_energies(file_list):
    """
    Predict surface energies for multiple structures.
    """
    results = {}

    print("\n--- Surface Energy Prediction ---")
    for f in file_list:
        print(f"\nProcessing {f} ...")
        gamma = predict_surface_energy(f)
        results[f] = gamma

    print("\n--- Summary ---")
    print(f"{'Structure':<20} {'Gamma (eV/A^2)':>18}")
    print("-"*40)

    for f, g in results.items():
        val = f"{g:.6f}" if g is not None else "Failed"
        print(f"{os.path.basename(f):<20} {val:>18}")

    print("-"*40)
    return results
