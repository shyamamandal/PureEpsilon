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
        return sorted(metals)            for line in f.readlines()[1:]:
                line = line.strip()
                if not line:
                    continue
                surface, value = line.split(":")
                data.append([surface.strip(), float(value.strip())])
        return data

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        print(f"\nNormalized Absolute Error for {metal}:\n")
        print(f"{'Surface (hkl)':<10} | {'|E_DFT - E_predicted| / N_atoms (meV/atom)':>35}")
        print("-" * 50)
        rows_to_print = data if num_rows is None else data[:num_rows]
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>35.8f}")

# ------------------------ Bounds ------------------------
class Bounds(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Bounds"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"MAE_{metal}.dat")
        data = []
        with open(path, "r") as f:
            for line in f.readlines()[1:]:
                line = line.strip()
                if not line:
                    continue
                parts = line.split()
                data.append([float(parts[0]), float(parts[1]), float(parts[2])])
        return data

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nMAE Bounds for {metal}:\n")
        print(f"{'Lower':>6} | {'Upper':>6} | {'MAE (meV)':>10}")
        print("-" * 28)
        for lower, upper, mae in rows_to_print:
            print(f"{lower:6.2f} | {upper:6.2f} | {mae:10.6f}")

# ------------------------ Epsilon Dat ------------------------
class EpsilonDat(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Epsilon_dat"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"Epsilon_Cons_{metal}.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    data.append(float(line))
        return data

    def print_table(self, metal):
        cn_labels = [
            "CN1-5", "CN6", "CN7", "CN8", "CN9",
            "CN10", "CN11", "CN12-bulk", "CN12-subsurface"
        ]
        data = self.load(metal)
        print(f"\nEpsilon values for {metal}:\n")
        print(f"{'Coordination':<15} | {'Epsilon (eV)':>12}")
        print("-" * 30)
        for label, value in zip(cn_labels, data):
            print(f"{label:<15} | {value:>12.6f}")

# ------------------------ Surface Energy ------------------------
class SurfaceEnergy(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Surface_energy"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_SE.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                data.append([parts[0], float(parts[1])])
        return data

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nSurface energies for {metal} (meV/Å^2):\n")
        print(f"{'Surface (hkl)':<10} | {'Surface Energy':>15}")
        print("-" * 30)
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>15.6f}")

# ------------------------ Surface Energy Predicted ------------------------
class SurfaceEnergyPredicted(SurfaceEnergy):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Surface_energy_predicted"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_predicted_SE.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                data.append([parts[0], float(parts[1])])
        return data

# ------------------------ Surface Energy Predicted All ------------------------
class SurfaceEnergyPredictedAll(SurfaceEnergyPredicted):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Surface_energy_predicted_all_surfaces"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_predicted_SE_all.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                data.append([parts[0], float(parts[1])])
        return data

# ------------------------ Total Energy ------------------------
class TotalEnergy(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Total_energy"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_E.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                surface, value = line.split(":")
                data.append([surface.strip(), float(value.strip())])
        return data

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nTotal energies for {metal} (eV):\n")
        print(f"{'Surface':<10} | {'Total Energy':>15}")
        print("-" * 30)
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>15.8f}")

# ------------------------ Total Energy Predicted ------------------------
class TotalEnergyPredicted(TotalEnergy):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Total_energy_predicted"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_predicted_E.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                surface, value = line.split(":")
                data.append([surface.strip(), float(value.strip())])
        return data

# ------------------------ Total Energy Predicted All ------------------------
class TotalEnergyPredictedAll(TotalEnergyPredicted):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Total_energy_predicted_all_surfaces"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_predicted_E_all.dat")
        data = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                surface, value = line.split(":")
                data.append([surface.strip(), float(value.strip())])
        return data
