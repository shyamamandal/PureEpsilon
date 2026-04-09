from wulffpack import SingleCrystal
from ase.io import write, read
from ase import Atoms
from ase.visualize import view
import os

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

default = 4.00  # default lattice constant used by WulffPack if unspecified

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
            if hkl_str == ["111_5", "100_4"]:  # skip reconstructed surface
                continue
            energy_meV = float(parts[1])
            energy_eV = energy_meV / 1000.0  # convert meV → eV
            hkl = tuple(int(x) for x in hkl_str)
            surface_energies[hkl] = energy_eV
    return surface_energies

def generate_wulff_shape(metal: str, natoms: int = 1000, source: str = "calculated", view_particle: bool = True):
    metal = metal.capitalize()
    if metal not in metal_list:
        raise ValueError(f"Metal {metal} not recognized. Must be one of {metal_list}")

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
            raise FileNotFoundError(f"Predicted surface energy file not found: {predicted_path}")
        filename = predicted_path
    else:
        if not os.path.exists(calculated_path):
            raise FileNotFoundError(f"Calculated surface energy file not found: {calculated_path}")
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
    for i in range(len(atoms)):
        atoms.positions[i] *= scaling_factor

    final_xyz = f"{metal}_wulff.xyz"
    write(final_xyz, atoms)
    print(f"Generated Wulff shape: {final_xyz} with {len(atoms)} atoms (scaled by {scaling_factor:.3f})")

    return atoms
