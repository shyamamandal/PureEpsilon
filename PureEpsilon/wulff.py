import os
from wulffpack import SingleCrystal
from ase.io import write
import importlib.resources as pkg_resources
import warnings

metal_list = [
    "Ti", "V", "Cr", "Mn", "Cu", "Ag", "Au", "Pt", "Pd", "Ni", "Co", "Fe",
    "Rh", "Ir", "Ru", "Os", "Nb", "Mo", "Tc", "Hf", "Ta", "Re", "Zr", "W"
]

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
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=DeprecationWarning)
        particle = SingleCrystal(surface_energies=surface_energies)  # Always Au by default

    tag = "dft" if source == "calculated" else "pred" if source == "predicted" else "custom"
    output_png = f"{metal}_wulff_{tag}.png"
    output_xyz = f"{metal}_wulff_{tag}.xyz"
    particle.view(save_as=output_png)
    write(output_xyz, particle.atoms)
    fix_xyz_metal_symbol(output_xyz, metal)
    print(f"Saved: {output_png}")
    print(f"Saved: {output_xyz}")
    return particle
