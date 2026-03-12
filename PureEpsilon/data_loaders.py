import numpy as np
from importlib.resources import files

class SurfaceEnergyLoader:
    """
    Loader for Surface Energy data files.

    Reads files from:
        PureEpsilon/Necessary_files/Surface_energy/

    Each file should be named <Metal>_SE.dat
    """

    def __init__(self):
        # Locate the folder inside the installed package
        self.data_dir = files("PureEpsilon.Necessary_files.Surface_energy")

    def load(self, metal):
        """
        Load surface energy data for a given metal.

        Parameters
        ----------
        metal : str
            Symbol of the metal, e.g., 'Ag', 'Pt'.

        Returns
        -------
        dict
            {
                'metal': metal symbol,
                'hkl': list of surface indices (str),
                'surface_energy': np.array of surface energies (float)
            }
        """
        file_path = self.data_dir / f"{metal}_SE.dat"

        if not file_path.is_file():
            raise FileNotFoundError(f"Surface energy file not found for {metal}")

        hkl = []
        energy = []

        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue  # skip empty or comment lines

                parts = line.split()
                hkl.append(parts[0])
                energy.append(float(parts[1]))

        return {"metal": metal, "hkl": hkl, "surface_energy": np.array(energy)}

    def list_metals(self):
        """
        Return a sorted list of available metals.
        """
        metals = []
        for f in self.data_dir.iterdir():
            if f.name.endswith("_SE.dat"):
                metals.append(f.name.replace("_SE.dat", ""))
        return sorted(metals)
