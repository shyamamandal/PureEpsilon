import numpy as np
from importlib.resources import files

class SurfaceEnergyLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Surface_energy")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_SE.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Surface energy file not found for {metal}")
        hkl, energy = [], []
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                hkl.append(parts[0])
                energy.append(float(parts[1]))
        return {"metal": metal, "hkl": hkl, "surface_energy": np.array(energy)}

    def list_metals(self):
        metals = [f.name.replace("_SE.dat","") for f in self.data_dir.iterdir() if f.name.endswith("_SE.dat")]
        return sorted(metals)


class AbsoluteSEErrorLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Absolute_SE_error")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_absolute_SE_error.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Absolute SE error file not found for {metal}")

        hkl, error = [], []
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"): 
                    continue
                parts = line.split()
                hkl.append(parts[0])
                error.append(float(parts[1]))

        return {"metal": metal, "hkl": hkl, "absolute_SE_error": np.array(error)}

    def list_metals(self):
        metals = [f.name.replace("_absolute_SE_error.dat","") 
                  for f in self.data_dir.iterdir() if f.name.endswith("_absolute_SE_error.dat")]
        return sorted(metals)


class AbsoluteSENormalizedErrorLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Absolute_error_normalized")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_normalized_absolute_error.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Absolute normalized SE error file not found for {metal}")

        hkl, error = [], []

        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith("#") or line.startswith("Label"):
                    continue

                line = line.replace(":", "")
                parts = line.split()

                hkl.append(parts[0])
                error.append(float(parts[1]))

        return {"metal": metal, "hkl": hkl, "normalized_absolute_SE_error": np.array(error)}

    def list_metals(self):
        metals = [
            f.name.replace("_normalized_absolute_error.dat","")
            for f in self.data_dir.iterdir()
            if f.name.endswith("_normalized_absolute_error.dat")
        ]
        return sorted(metals)


class EpsilonDataLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Epsilon_dat")

        # fixed surface order corresponding to file rows
        self.surface_labels = [
            "1-5", "6", "7", "8", "9", "10",
            "12-bulk", "12-subsurface"
        ]

    def load(self, metal):
        file_path = self.data_dir / f"Epsilon_Cons_{metal}.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Epsilon file not found for {metal}")

        epsilon = []

        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                epsilon.append(float(line))

        hkl = self.surface_labels[:len(epsilon)]

        return {
            "metal": metal,
            "hkl": hkl,
            "epsilon": np.array(epsilon)
        }
    def list_metals(self):
        metals = [
            f.name.replace("Epsilon_Cons_", "").replace(".dat", "")
            for f in self.data_dir.iterdir()
            if f.name.startswith("Epsilon_Cons_") and f.name.endswith(".dat")
        ]
        return sorted(metals)


class PredictedSurfaceEnergyLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Surface_energy_predicted")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_predicted_SE.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Predicted surface energy file not found for {metal}")

        hkl, energy = [], []

        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                parts = line.split()
                hkl.append(parts[0])
                energy.append(float(parts[1]))

        return {
            "metal": metal,
            "hkl": hkl,
            "predicted_surface_energy": np.array(energy)
        }

    def list_metals(self):
        metals = [
            f.name.replace("_predicted_SE.dat", "")
            for f in self.data_dir.iterdir()
            if f.name.endswith("_predicted_SE.dat")
        ]
        return sorted(metals)

import numpy as np
from importlib.resources import files


class SurfaceEnergyPredictedAllSurfacesLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Surface_energy_predicted_all_surfaces")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_predicted_SE_all.dat"

        if not file_path.is_file():
            raise FileNotFoundError(
                f"Predicted surface energy (all surfaces) file not found for {metal}"
            )

        hkl, energy = [], []

        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith("#"):
                    continue

                parts = line.split()

                hkl.append(parts[0])
                energy.append(float(parts[1]))

        return {
            "metal": metal,
            "hkl": hkl,
            "surface_energy_predicted_all_surfaces": np.array(energy)
        }

    def list_metals(self):
        metals = [
            f.name.replace("_predicted_SE_all.dat", "")
            for f in self.data_dir.iterdir()
            if f.name.endswith("_predicted_SE_all.dat")
        ]

        return sorted(metals)


# ---------------- Total Energy Loaders ----------------

class TotalEnergyLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Total_energy")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_E.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Total energy file not found for {metal}")

        hkl, energy = [], []
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                # split on colon
                parts = line.split(":")
                hkl.append(parts[0].strip())
                energy.append(float(parts[1].strip()))
        return {"metal": metal, "hkl": hkl, "total_energy": np.array(energy)}

    def list_metals(self):
        metals = [
            f.name.replace("_E.dat", "")
            for f in self.data_dir.iterdir()
            if f.name.endswith("_E.dat")
        ]
        return sorted(metals)


class PredictedTotalEnergyLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Total_energy_predicted")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_predicted_E.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Predicted total energy file not found for {metal}")

        hkl, energy = [], []
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split(":")
                hkl.append(parts[0].strip())
                energy.append(float(parts[1].strip()))
        return {"metal": metal, "hkl": hkl, "predicted_total_energy": np.array(energy)}

    def list_metals(self):
        metals = [
            f.name.replace("_predicted_E.dat", "")
            for f in self.data_dir.iterdir()
            if f.name.endswith("_predicted_E.dat")
        ]
        return sorted(metals)


class TotalEnergyPredictedAllSurfacesLoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Total_energy_predicted_all_surfaces")

    def load(self, metal):
        file_path = self.data_dir / f"{metal}_predicted_E_all.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Predicted total energy (all surfaces) file not found for {metal}")

        hkl, energy = [], []
        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split(":")
                hkl.append(parts[0].strip())
                energy.append(float(parts[1].strip()))
        return {
            "metal": metal,
            "hkl": hkl,
            "total_energy_predicted_all_surfaces": np.array(energy)
        }

    def list_metals(self):
        metals = [
            f.name.replace("_predicted_E_all.dat", "")
            for f in self.data_dir.iterdir()
            if f.name.endswith("_predicted_E_all.dat")
        ]
        return sorted(metals)


import numpy as np
from importlib.resources import files

class BoundMAELoader:
    def __init__(self):
        self.data_dir = files("PureEpsilon.Necessary_files.Bounds")

    def load(self, metal):
        file_path = self.data_dir / f"MAE_{metal}.dat"
        if not file_path.is_file():
            raise FileNotFoundError(f"Bound MAE file not found for {metal}")

        lower_bound, upper_bound, mae = [], [], []

        with open(file_path, "r") as f:
            for line in f:
                line = line.strip()

                # Skip empty lines, comment lines, and header row
                if not line or line.startswith("#") or line.startswith("lower_bound"):
                    continue

                parts = line.split()

                # Convert values, safely handle nan
                try:
                    lb = int(parts[0])
                    ub = int(parts[1])
                    m = float(parts[2])
                except ValueError:
                    # Skip invalid rows
                    continue

                lower_bound.append(lb)
                upper_bound.append(ub)
                mae.append(m)

        return {
            "metal": metal,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "mae": np.array(mae)
        }

    def list_metals(self):
        metals = [
            f.name.replace("MAE_", "").replace(".dat", "")
            for f in self.data_dir.iterdir()
            if f.name.startswith("MAE_") and f.name.endswith(".dat")
        ]
        return sorted(metals)

    # ---------------- NEW METHOD ----------------
    def get_min_mae(self, metal):
        """
        Returns the (lower_bound, upper_bound) pair with the minimum MAE,
        ignoring NaN values.
        """
        data = self.load(metal)
        mae = data["mae"]
        lower = data["lower_bound"]
        upper = data["upper_bound"]

        # Ignore NaN values when finding minimum
        idx = np.nanargmin(mae)  # returns the index of minimum ignoring nan

        return {
            "metal": metal,
            "lower_bound": lower[idx],
            "upper_bound": upper[idx],
            "mae": mae[idx]
        }
