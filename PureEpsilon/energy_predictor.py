# PureEpsilon/energy_predictor.py
import os
import numpy as np
from .coordination import cn_matrix_as_array
from ase.io import read


def predict_structure_energy(struct_file, save_individual=True):
    """
    Predict total energy (BE_cons) for a single structure.

    Parameters
    ----------
    struct_file : str
        Path to the structure file (POSCAR, CONTCAR, .xyz, etc.)
    save_individual : bool
        If True, saves E_cons_{filename}.dat in the current folder.

    Returns
    -------
    float | None
        Predicted total energy in eV, or None if an error occurred.
    """
    if not os.path.isfile(struct_file):
        print(f"File {struct_file} not found.")
        return None

    # Identify metal from structure
    try:
        atoms = read(struct_file)
        metal = atoms[0].symbol
    except Exception as e:
        print(f"Could not read metal from {struct_file}: {e}")
        return None

    # Path to epsilon file
    epsilon_file = os.path.join(
        os.path.dirname(__file__),
        "Necessary_files",
        "Epsilon_dat",
        f"Epsilon_Cons_{metal}.dat"
    )

    if not os.path.exists(epsilon_file):
        print(f"{epsilon_file} not found for metal {metal}. Cannot compute energy.")
        return None

    # Load constrained epsilon
    try:
        epsilon_constrained = np.loadtxt(epsilon_file)
    except Exception as e:
        print(f"Could not load {epsilon_file}: {e}")
        return None

    # Build coordination matrix
    try:
        M = cn_matrix_as_array(struct_file)  # shape (1,9)
    except Exception as e:
        print(f"Failed to build coordination matrix: {e}")
        return None

    # Compute total energy
    try:
        E_cons = M @ epsilon_constrained
        energy = float(E_cons[0])

        if save_individual:
            # Save with filename prefix to avoid overwriting
            fname = os.path.basename(struct_file)
            out_file = f"E_cons_{fname}.dat"
            np.savetxt(out_file, E_cons, fmt="%.4f")
        return energy
    except Exception as e:
        print(f"Failed to predict E_cons: {e}")
        return None


def predict_multiple_structures(file_list):
    """
    Predict energies for multiple structures.

    Parameters
    ----------
    file_list : list of str
        List of structure filenames.

    Returns
    -------
    dict
        Dictionary mapping filename → predicted energy (None if failed)
    """
    energies = {}
    print("\n--- Predicting energies for multiple structures ---")
    for f in file_list:
        print(f"\nProcessing {f} ...")
        energy = predict_structure_energy(f)
        energies[f] = energy

    # Print summary table
    print("\n--- Summary of Predicted Energies ---")
    print(f"{'Structure':<20} {'Energy (eV)':>12}")
    print("-"*34)
    for f, e in energies.items():
        energy_str = f"{e:.4f}" if e is not None else "Failed"
        print(f"{os.path.basename(f):<20} {energy_str:>12}")
    print("-"*34)
    return energies
