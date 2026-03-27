import os
from wulffpack import SingleCrystal
from ase.io import write
from ase.build import bulk
import importlib.resources as pkg_resources
import warnings

metal_list = [
    "Ti", "V", "Cr", "Mn", "Cu", "Ag", "Au", "Pt", "Pd", "Ni", "Co", "Fe",
    "Rh", "Ir", "Ru", "Os", "Nb", "Mo", "Tc", "Hf", "Ta", "Re", "Zr", "W"
]

fcc_lattice_constants = {
    'Ti': 4.08,
    'V': 3.80,
    'Cr': 3.61,
    'Mn': 3.50,
    'Fe': 3.46,
    'Co': 3.46,
    'Ni': 3.53,
    'Cu': 3.67,
    'Zr': 4.54,
    'Nb': 4.24,
    'Mo': 4.00,
    'Tc': 3.87,
    'Ru': 3.81,
    'Rh': 3.85,
    'Pd': 3.98,
    'Ag': 4.20,
    'Hf': 4.46,
    'Ta': 4.21,
    'W': 4.02,
    'Re': 3.91,
    'Os': 3.86,
    'Ir': 3.88,
    'Pt': 3.99,
    'Au': 4.21
}

def parse_se_file(input_file):
    surface_energies = {}
    with open(input_file, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            hkl_str = parts[0]
            energy = float(parts[1])
            if "_" in hkl_str:
                hkl_str = hkl_str.split("_")[0]
            if hkl_str.isdigit() and len(hkl_str) == 3:
                indices = tuple(int(x) for x in hkl_str)
            else:
                hkl_str = hkl_str.replace(",", " ")
                indices = tuple(int(x) for x in hkl_str.split())
            if len(indices) == 3:
                surface_energies[indices] = energy
    return surface_energies

def fix_xyz_metal_symbol(xyz_file, metal):
    with open(xyz_file, "r") as f:
        lines = f.readlines()
    for i in range(2, len(lines)):
        parts = lines[i].split()
        if parts[0] == "Au":
            parts[0] = metal
        lines[i] = " ".join(parts) + "\n"
    with open(xyz_file, "w") as f:
        f.writelines(lines)

def generate_wulff_shape(metal, source="calculated", se_file=None, normalize=True):
    if metal not in metal_list:
        raise ValueError(f"{metal} not supported: {metal_list}")
    if se_file is not None:
        input_file = se_file
    elif source == "calculated":
        input_file = pkg_resources.files("PureEpsilon") / "Necessary_files" / "Surface_energy" / f"{metal}_SE.dat"
        if not input_file.exists():
            raise FileNotFoundError(f"Packaged DFT SE file not found for {metal}")
    elif source == "predicted":
        input_file = pkg_resources.files("PureEpsilon") / "Necessary_files" / "Surface_energy_predicted_all_surfaces" / f"{metal}_predicted_SE_all.dat"
        if not input_file.exists():
            raise FileNotFoundError(f"Packaged predicted SE file not found for {metal}")
    else:
        raise ValueError("source must be 'calculated' or 'predicted'")

    surface_energies = parse_se_file(str(input_file))
    if not surface_energies:
        raise ValueError("No valid surface energies found in the file")
    if normalize:
        min_energy = min(surface_energies.values())
        surface_energies = {k: v / min_energy for k, v in surface_energies.items()}

    a = fcc_lattice_constants.get(metal)
    if a is not None:
        primitive = bulk(metal, "fcc", a=a)
    else:
        primitive = None  # fallback to default Au lattice in SingleCrystal

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=DeprecationWarning)
        if primitive is not None:
            particle = SingleCrystal(surface_energies=surface_energies, primitive_structure=primitive)
        else:
            particle = SingleCrystal(surface_energies=surface_energies)

    tag = "dft" if source == "calculated" else "pred" if source == "predicted" else "custom"
    output_png = f"{metal}_wulff_{tag}.png"
    output_xyz = f"{metal}_wulff_{tag}.xyz"
    particle.view(save_as=output_png)
    write(output_xyz, particle.atoms)
    fix_xyz_metal_symbol(output_xyz, metal)
    print(f"Saved: {output_png}")
    print(f"Saved: {output_xyz}")
    return particle
