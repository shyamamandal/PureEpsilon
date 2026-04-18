import os
import csv
import numpy as np
from scipy.spatial import ConvexHull

from wulffpack import SingleCrystal
from ase.io import write, read

metal_list = [
    "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zr", "Nb", "Mo", "Tc", "Ru",
    "Rh", "Pd", "Ag", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au"
]

lattice_constant = {
    'Ti': 4.08, 'V': 3.80, 'Cr': 3.61, 'Mn': 3.50, 'Fe': 3.46, 'Co': 3.46,
    'Ni': 3.53, 'Cu': 3.67, 'Zr': 4.54, 'Nb': 4.24, 'Mo': 4.00, 'Tc': 3.87,
    'Ru': 3.81, 'Rh': 3.85, 'Pd': 3.98, 'Ag': 4.20, 'Hf': 4.46, 'Ta': 4.21,
    'W': 4.02, 'Re': 3.91, 'Os': 3.86, 'Ir': 3.88, 'Pt': 3.99, 'Au': 4.21
}

default = 4.00  # default lattice constant used by WulffPack

def get_data_path(*paths):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_dir, *paths)


def read_surface_energies(filename):
    surface_energies = {}
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue

            parts = line.split()
            hkl_str = parts[0]

            if hkl_str in ["111_5", "100_4"]:  # skip reconstructed
                continue

            energy_meV = float(parts[1])
            energy_eV = energy_meV / 1000.0

            hkl = tuple(int(x) for x in hkl_str)
            surface_energies[hkl] = energy_eV

    return surface_energies


def init_csv(metal):
    csv_file = f"{metal}_analysis.csv"

    if not os.path.exists(csv_file):
        with open(csv_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "natoms_target",
                "actual_atoms",
                "surface_area",
                "volume",
                "edge_length",
                "num_corners",
                "total_surface_energy",
                "avg_surface_energy"
            ])

    return csv_file


def generate_wulff_shape(
    metal: str,
    natoms: int = 1000,
    source: str = "calculated",
    view_particle: bool = True
):

    metal = metal.capitalize()

    if metal not in metal_list:
        raise ValueError(f"Metal {metal} not recognized.")

    predicted_path = get_data_path(
        "Necessary_files",
        "Surface_energy_predicted_all_surfaces",
        f"{metal}_predicted_SE_all.dat"
    )

    calculated_path = get_data_path(
        "Necessary_files",
        "Surface_energy",
        f"{metal}_SE.dat"
    )

    if source == "predicted":
        if not os.path.exists(predicted_path):
            raise FileNotFoundError(predicted_path)
        filename = predicted_path
    else:
        if not os.path.exists(calculated_path):
            raise FileNotFoundError(calculated_path)
        filename = calculated_path

    surface_energies = read_surface_energies(filename)

    particle = SingleCrystal(surface_energies, natoms=natoms)

    if view_particle:
        particle.view()

    temp_xyz = f"{metal}_wulff_temp.xyz"
    write(temp_xyz, particle.atoms)

    atoms = read(temp_xyz)

    atoms.set_chemical_symbols([metal] * len(atoms))

    scaling_factor = lattice_constant.get(metal, default) / default
    atoms.positions *= scaling_factor

    final_xyz = f"{metal}_wulff.xyz"
    write(final_xyz, atoms)

    print(f"Generated Wulff shape: {final_xyz} with {len(atoms)} atoms "
          f"(scaled by {scaling_factor:.3f})")

    csv_file = init_csv(metal)

    positions = atoms.get_positions()
    actual_atoms = len(atoms)

    hull = ConvexHull(positions)

    total_surface_area = hull.area
    volume = hull.volume

    edges = set()
    for simplex in hull.simplices:
        for i in range(len(simplex)):
            for j in range(i + 1, len(simplex)):
                edge = tuple(sorted((simplex[i], simplex[j])))
                edges.add(edge)

    total_edge_length = sum(
        np.linalg.norm(positions[i] - positions[j])
        for i, j in edges
    )

    num_corners = len(hull.vertices)

    total_surface_energy = 0.0
    total_area_weighted = 0.0

    for hkl, fraction in particle.facet_fractions.items():
        gamma = surface_energies.get(hkl, 0.0)
        facet_area = fraction * total_surface_area

        total_surface_energy += gamma * facet_area
        total_area_weighted += facet_area

    avg_surface_energy = (
        total_surface_energy / total_area_weighted
        if total_area_weighted > 0 else 0.0
    )

    print("---- Analysis ----")
    print(f"Surface Area: {total_surface_area:.4f} Å²")
    print(f"Volume: {volume:.4f} Å³")
    print(f"Edge Length: {total_edge_length:.4f} Å")
    print(f"Corners: {num_corners}")
    print(f"Total Surface Energy: {total_surface_energy:.6f} eV")
    print(f"Avg Surface Energy: {avg_surface_energy:.6f} eV/Å²")
    print("-------------------\n")

    with open(csv_file, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            natoms,
            actual_atoms,
            total_surface_area,
            volume,
            total_edge_length,
            num_corners,
            total_surface_energy,
            avg_surface_energy
        ])

    return atoms
