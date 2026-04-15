import os
from ase.io import read
from ase.neighborlist import NeighborList
from ase.data import covalent_radii
import numpy as np

def read_structure(file_path):
    basename = os.path.basename(file_path).lower()
    ext = os.path.splitext(file_path)[1].lower()
    if ext in [".vasp", ".poscar", ".contcar"] or basename in ["poscar", "contcar"]:
        return read(file_path, format="vasp")
    elif ext == ".xyz":
        return read(file_path, format="xyz")
    else:
        return read(file_path)  # ASE auto-detect

def compute_cn_matrix(file_path, cutoff_factor=None):
    atoms = read_structure(file_path)
    if cutoff_factor is None:
        metal = atoms[0].symbol
        cutoff_factor = 1.0 if metal == "Ti" else 1.01

    cn_counts = {4:0, 5:0, 6:0, 7:0, 8:0, 9:0, 10:0, 11:0, "12-subsurface":0, "12-bulk":0}

    radii = [covalent_radii[a.number] for a in atoms]
    cutoffs = [cutoff_factor * r for r in radii]
    nl = NeighborList(cutoffs, self_interaction=False, bothways=True)
    nl.update(atoms)

    for i, atom in enumerate(atoms):
        neighbors_idx, _ = nl.get_neighbors(i)
        CN = len(neighbors_idx)

        if CN == 12:
            neighbor_CNs = [len(nl.get_neighbors(j)[0]) for j in neighbors_idx]
            key = "12-bulk" if all(n in [11, 12] for n in neighbor_CNs) else "12-subsurface"
        else:
            key = CN

        if key in cn_counts:
            cn_counts[key] += 1

    return cn_counts


def cn_matrix_as_array(file_path, cutoff_factor=None):
    result = compute_cn_matrix(file_path, cutoff_factor)
    keys_order = [4, 5, 6, 7, 8, 9, 10, 11, "12-subsurface", "12-bulk"]
    arr = np.array([result[k] for k in keys_order], dtype=float).reshape(1, -1)
    return arr
