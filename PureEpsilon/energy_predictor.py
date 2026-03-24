# PureEpsilon/energy_predictor.py
import os
import numpy as np
from .coordination import compute_cn_matrix


def predict_structure_energy(struct_file):
    """
    Predict total energy (BE_cons) of a structure using Epsilon_Cons_{Metal}.dat.

    Parameters
    ----------
    struct_file : str
        Path to the structure file (POSCAR, CONTCAR, .xyz, etc.)

    Returns
    -------
    float | None
        Predicted total energy in eV, or None if an error occurred.
    """
    if not os.path.isfile(struct_file):
        print(f"File {struct_file} not found.")
        return None

    # --- Identify metal from structure ---
    try:
        from ase.io import read
        atoms = read(struct_file)
        metal = atoms[0].symbol
    except Exception as e:
        print(f"Could not read metal from {struct_file}: {e}")
        return None

    # --- Path to epsilon file ---
    epsilon_file = os.path.join(
        os.path.dirname(__file__),
        "Necessary_files",
        "Epsilon_dat",
        f"Epsilon_Cons_{metal}.dat"
    )

    if not os.path.exists(epsilon_file):
        print(f"{epsilon_file} not found for metal {metal}. Cannot compute energy.")
        return None

    # --- Load constrained epsilon ---
    try:
        epsilon_constrained = np.loadtxt(epsilon_file)
    except Exception as e:
        print(f"Could not load {epsilon_file}: {e}")
        return None

    # --- Build coordination matrix for this structure ---
    try:
        result = compute_cn_matrix(struct_file)
        CN_keys = list(range(5, 14))  # CN 5..13
        M = np.array([result[k] for k in CN_keys], dtype=float).reshape(1, -1)
    except Exception as e:
        print(f"Failed to build coordination matrix: {e}")
        return None

    # --- Compute total energy ---
    try:
        E_cons = M @ epsilon_constrained
        energy = float(E_cons[0])
        # Save to file
        np.savetxt("E_cons.dat", E_cons, fmt="%.6f")
        print(f"\nTotal energy predicted successfully in eV for {struct_file}: {energy:.4f} eV")
        print("E_cons.dat written to the current directory.")
        return energy
    except Exception as e:
        print(f"Failed to predict E_cons: {e}")
        return None
