# PureEpsilon/wulff.py
import os
from wulffpack import SingleCrystal
from ase.io import write
import importlib.resources as pkg_resources

def generate_wulff_shape(metal, source="calculated", se_file=None):
    """
    Build and save Wulff shape for a given metal.

    Parameters
    ----------
    metal : str
        Metal symbol, e.g., "Pt"
    source : str
        "calculated" → uses packaged DFT surface energies
        "predicted" → uses packaged predicted surface energies
    se_file : str or None
        Optional user-supplied surface energy file. Overrides packaged files.
    """

    if metal not in metal_list:
        raise ValueError(f"{metal} not supported: {metal_list}")

    # ---------------------------
    # Select surface energy file
    # ---------------------------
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

    print(f"Using surface energy file: {input_file}")

    # ---------------------------
    # Parse surface energies
    # ---------------------------
    surface_energies = parse_se_file(str(input_file))
    if not surface_energies:
        raise ValueError("No valid surface energies found in the file")

    # Optional: normalize energies
    min_energy = min(surface_energies.values())
    surface_energies = {k: v / min_energy for k, v in surface_energies.items()}

    # ---------------------------
    # Build Wulff shape
    # ---------------------------
    particle = SingleCrystal(surface_energies=surface_energies)

    tag = "dft" if source == "calculated" else "pred"
    output_png = f"{metal}_wulff_{tag}.png"
    output_xyz = f"{metal}_wulff_{tag}.xyz"

    particle.view(save_as=output_png)
    write(output_xyz, particle.atoms)

    print(f"Saved: {output_png}")
    print(f"Saved: {output_xyz}")

    return particle
