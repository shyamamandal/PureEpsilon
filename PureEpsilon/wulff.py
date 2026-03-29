import os
from wulffpack import SingleCrystal
from ase.io import write
from ase.build import bulk
import importlib.resources as pkg_resources
import warnings
from matplotlib.patches import Patch
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

# -----------------------------
# Metals and lattice constants
# -----------------------------
metal_list = [
    "Ti", "V", "Cr", "Mn", "Cu", "Ag", "Au", "Pt", "Pd", "Ni", "Co", "Fe",
    "Rh", "Ir", "Ru", "Os", "Nb", "Mo", "Tc", "Hf", "Ta", "Re", "Zr", "W"
]
fcc_lattice_constants = {
    'Ti': 4.08, 'V': 3.80, 'Cr': 3.61, 'Mn': 3.50, 'Fe': 3.46, 'Co': 3.46,
    'Ni': 3.53, 'Cu': 3.67, 'Zr': 4.54, 'Nb': 4.24, 'Mo': 4.00, 'Tc': 3.87,
    'Ru': 3.81, 'Rh': 3.85, 'Pd': 3.98, 'Ag': 4.20, 'Hf': 4.46, 'Ta': 4.21,
    'W': 4.02, 'Re': 3.91, 'Os': 3.86, 'Ir': 3.88, 'Pt': 3.99, 'Au': 4.21
}

# -----------------------------
# Surface colors (distinct + grayscale)
# -----------------------------
surface_colors = {
    # 1xx
    (1,0,0): "#ff0000", (1,1,0): "#ff8000", (1,1,1): "#ffff00",
    # 2xx
    (2,1,0): "#80ff00", (2,1,1): "#00ff00", (2,2,1): "#00ff80",
    # 3xx
    (3,1,0): "#00ffff", (3,1,1): "#0080ff", (3,2,0): "#0000ff",
    (3,2,1): "#8000ff", (3,2,2): "#ff00ff", (3,3,1): "#ff0080",
    (3,3,2): "#cc0000",
    # 4xx
    (4,1,0): "#ff6666", (4,1,1): "#ff9966", (4,2,1): "#ffcc66",
    (4,3,0): "#ccff66", (4,3,1): "#99ff66", (4,3,2): "#66ff66",
    (4,3,3): "#66ff99", (4,4,1): "#66ffcc", (4,4,3): "#66ffff",
    # 5xx
    (5,1,0): "#6699ff", (5,1,1): "#6666ff", (5,2,0): "#9966ff",
    (5,2,1): "#cc66ff", (5,2,2): "#ff66ff", (5,3,0): "#ff66cc",
    (5,3,1): "#ff6699", (5,3,2): "#ff6666", (5,3,3): "#ff3333",
    (5,4,0): "#cccccc", (5,4,1): "#b3b3b3", (5,4,2): "#999999",
    (5,4,3): "#808080", (5,4,4): "#666666",
    (5,5,1): "#4d4d4d", (5,5,2): "#333333", (5,5,3): "#1a1a1a",
    (5,5,4): "#0d0d0d"
}

# -----------------------------
# Parse SE files
# -----------------------------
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

# -----------------------------
# Fix XYZ symbol
# -----------------------------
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

# -----------------------------
# Generate Wulff shape
# -----------------------------
def generate_wulff_shape(metal, source="calculated", se_file=None, normalize=True):
    if metal not in metal_list:
        raise ValueError(f"{metal} not supported: {metal_list}")

    # Determine SE file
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

    # Parse surface energies
    surface_energies = parse_se_file(str(input_file))
    if not surface_energies:
        raise ValueError("No valid surface energies found in the file")
    if normalize:
        min_energy = min(surface_energies.values())
        surface_energies = {k: v / min_energy for k, v in surface_energies.items()}

    # Prepare primitive structure
    a = fcc_lattice_constants.get(metal)
    if a is not None:
        primitive = bulk(metal, "fcc", a=a)
    else:
        primitive = None

    # Map available surfaces to colors
    face_colors = {k: surface_colors[k] for k in surface_energies if k in surface_colors}

    # Create Wulff particle
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=DeprecationWarning)
        if primitive is not None:
            particle = SingleCrystal(
                surface_energies=surface_energies,
                primitive_structure=primitive,
                face_colors=face_colors
            )
        else:
            particle = SingleCrystal(
                surface_energies=surface_energies,
                face_colors=face_colors
            )

    # Output file names
    tag = "dft" if source == "calculated" else "pred" if source == "predicted" else "custom"
    output_png = f"{metal}_wulff_{tag}.png"
    output_xyz = f"{metal}_wulff_{tag}.xyz"

    # ---- Plot with legend ----
    fig, ax = plt.subplots(figsize=(6,6))
    particle.view(ax=ax)  # draw Wulff crystal on axis

    # Create legend
    legend_elements = []
    for hkl, color in face_colors.items():
        label = f"{hkl[0]}{hkl[1]}{hkl[2]}"
        legend_elements.append(Patch(facecolor=color, edgecolor='black', label=label))
    legend_elements = sorted(legend_elements, key=lambda x: x.get_label())
    ax.legend(
        handles=legend_elements,
        title="Surfaces (hkl)",
        bbox_to_anchor=(1.05, 1),
        loc='upper left',
        fontsize=8,
        title_fontsize=10
    )

    plt.tight_layout()
    plt.savefig(output_png, dpi=300, bbox_inches='tight')
    plt.close()

    # Save xyz and fix metal symbols
    write(output_xyz, particle.atoms)
    fix_xyz_metal_symbol(output_xyz, metal)

    print(f"Saved: {output_png}")
    print(f"Saved: {output_xyz}")

    return particle
