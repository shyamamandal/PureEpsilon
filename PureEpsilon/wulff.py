import os
from wulffpack import SingleCrystal
from ase.io import write
from ase.build import bulk
import warnings
from matplotlib.patches import Patch
import matplotlib.pyplot as plt

# -----------------------------
# Supported metals and FCC lattice constants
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
# Distinct colors + gray shades
# -----------------------------
surface_colors = {
    (1,0,0): "#ff0000", (1,1,0): "#ff8000", (1,1,1): "#ffff00",
    (2,1,0): "#80ff00", (2,1,1): "#00ff00", (2,2,1): "#00ff80",
    (3,1,0): "#00ffff", (3,1,1): "#0080ff", (3,2,0): "#0000ff",
    (3,2,1): "#8000ff", (3,2,2): "#ff00ff", (3,3,1): "#ff0080",
    (3,3,2): "#cc0000",
    (4,1,0): "#ff6666", (4,1,1): "#ff9966", (4,2,1): "#ffcc66",
    (4,3,0): "#ccff66", (4,3,1): "#99ff66", (4,3,2): "#66ff66",
    (4,3,3): "#66ff99", (4,4,1): "#66ffcc", (4,4,3): "#66ffff",
    (5,1,0): "#6699ff", (5,1,1): "#6666ff", (5,2,0): "#9966ff",
    (5,2,1): "#cc66ff", (5,2,2): "#ff66ff", (5,3,0): "#ff66cc",
    (5,3,1): "#ff6699", (5,3,2): "#ff6666", (5,3,3): "#ff3333",
    (5,4,0): "#cccccc", (5,4,1): "#b3b3b3", (5,4,2): "#999999",
    (5,4,3): "#808080", (5,4,4): "#666666",
    (5,5,1): "#4d4d4d", (5,5,2): "#333333", (5,5,3): "#1a1a1a",
    (5,5,4): "#0d0d0d"
}

# -----------------------------
# Generate Wulff shape
# -----------------------------
def generate_wulff_shape(metal):
    """Build and save Wulff shape for a given metal using its *_SE.txt file."""

    if metal not in metal_list:
        raise ValueError(f"{metal} not in supported FCC metal list: {metal_list}")

    input_file = f"{metal}_SE.txt"

    # -----------------------------
    # Parse surface energies
    # -----------------------------
    surface_energies = {}
    with open(input_file, "r") as file:
        for line in file:
            line = line.strip()
            if not line or not line.startswith("poscar_"):
                continue

            parts = line.split("|")
            if len(parts) < 2:
                continue

            miller_str = parts[0].split("_")[1].strip()
            energy = float(parts[1].strip())

            if len(miller_str) == 3 and miller_str.isdigit():
                indices = tuple(int(x) for x in miller_str)
            else:
                indices = tuple(int(x) for x in miller_str.replace(",", " ").split())

            if len(indices) == 3:
                surface_energies[indices] = energy

    # -----------------------------
    # Build primitive structure
    # -----------------------------
    a = fcc_lattice_constants.get(metal)
    if a is not None:
        primitive = bulk(metal, "fcc", a=a)
    else:
        primitive = None

    # -----------------------------
    # Build Wulff particle
    # -----------------------------
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=DeprecationWarning)
        if primitive is not None:
            particle = SingleCrystal(surface_energies=surface_energies, primitive_structure=primitive)
        else:
            particle = SingleCrystal(surface_energies=surface_energies)

    # -----------------------------
    # Assign colors for plotting
    # -----------------------------
    colors = {k: surface_colors[k] for k in particle.surface_energies if k in surface_colors}

    output_png = f"{metal}_single_particle.png"
    output_xyz = f"{metal}_single_crystal.xyz"

    # -----------------------------
    # Plot Wulff with legend and white background
    # -----------------------------
    fig, ax = plt.subplots(figsize=(6,6), facecolor='white')
    ax.set_facecolor('white')

    particle.view(ax=ax, colors=colors, linewidth=0.3, alpha=0.9)

    legend_elements = []
    for hkl, color in colors.items():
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
    plt.savefig(output_png, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

    # -----------------------------
    # Save XYZ
    # -----------------------------
    write(output_xyz, particle.atoms)

    print(f"\nSaved image: {output_png}")
    print(f"Saved XYZ structure: {output_xyz}")
