# PureEpsilon/coordination.py
from ase.io import read
from ase.neighborlist import NeighborList
from ase.data import covalent_radii
import numpy as np
import os


def read_structure(file_path):
    """
    Read atomic structure from POSCAR, CONTCAR, or XYZ file.

    Parameters
    ----------
    file_path : str
        Path to the structure file.

    Returns
    -------
    ase.Atoms
        ASE Atoms object.
    """
    # Detect file type
    basename = os.path.basename(file_path).lower()
    ext = os.path.splitext(file_path)[1].lower()

    if ext in [".vasp", ".poscar", ".contcar"] or basename in ["poscar", "contcar"]:
        return read(file_path, format="vasp")
    elif ext == ".xyz":
        return read(file_path, format="xyz")
    else:
        # Try ASE auto-detect
        return read(file_path)


def compute_cn_matrix(file_path, cutoff_factor=None):
    """
    Compute coordination numbers for each atom in a POSCAR, CONTCAR, or XYZ file.

    Parameters
    ----------
    file_path : str
        Path to the structure file.
    cutoff_factor : float, optional
        Multiplier for covalent radii to determine neighbor cutoff.

    Returns
    -------
    dict[int, int]
        Dictionary mapping coordination number (5–13) to count of atoms.
    """
    atoms = read_structure(file_path)

    if cutoff_factor is None:
        metal = atoms[0].symbol
        cutoff_factor = 1.0 if metal == "Ti" else 1.01

    cn_bins = list(range(5, 14))
    cn_counts = {cn: 0 for cn in cn_bins}

    radii = [covalent_radii[a.number] for a in atoms]
    cutoffs = [cutoff_factor * r for r in radii]

    nl = NeighborList(cutoffs, self_interaction=False, bothways=True)
    nl.update(atoms)

    for i, atom in enumerate(atoms):
        neighbors_idx, _ = nl.get_neighbors(i)
        CN = len(neighbors_idx)

        # Bulk vs subsurface rule for CN=12
        if CN == 12:
            neighbor_CNs = [len(nl.get_neighbors(j)[0]) for j in neighbors_idx]
            effective_CN = 12 if all(n == 12 for n in neighbor_CNs) else 13
        else:
            effective_CN = CN

        if effective_CN in cn_bins:
            cn_counts[effective_CN] += 1

    return cn_counts


def cn_matrix_as_array(file_path, cutoff_factor=None):
    """
    Return coordination numbers as a 1x9 numpy array (CN 5–13).

    Parameters
    ----------
    file_path : str
        Path to the structure file.
    cutoff_factor : float, optional
        Multiplier for covalent radii to determine neighbor cutoff.

    Returns
    -------
    numpy.ndarray
        1x9 array with counts of atoms having CN 5–13.
    """
    result = compute_cn_matrix(file_path, cutoff_factor)
    arr = np.array([result[cn] for cn in range(5, 14)], dtype=float).reshape(1, -1)
    return arr
