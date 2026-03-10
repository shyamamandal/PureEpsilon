# PureEpsilon/data_loaders.py
import os
from pathlib import Path
import PureEpsilon
from .base_loader import BaseDataLoader


# ------------------------ Absolute SE Error ------------------------
class AbsoluteSEError(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Absolute_SE_error"
        super().__init__(str(base_path))

    def load(self, metal):
        return self.load_file(f"{metal}_absolute_SE_error.dat")

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        print(f"\nSurface SE differences for {metal}:\n")
        print(f"{'Surface (hkl)':<10} | {'|SE_DFT - SE_predicted| (meV/Å^2)':>25}")
        print("-" * 50)
        rows_to_print = data if num_rows is None else list(data.items())[:num_rows]
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>25.8f}")


# ------------------------ Absolute Error Normalized ------------------------
class AbsoluteErrorNormalized(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            base_path = Path(PureEpsilon.__file__).parent / "Necessary_files" / "Absolute_error_normalized"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_normalized_absolute_error.dat")
        data = []
        with open(path, "r") as f:
            lines = f.readlines()
            for line in lines[1:]:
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
            lines = f.readlines()
            for line in lines[1:]:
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

    def print_table(self, metal, num_rows=None):
        super().print_table(metal, num_rows)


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
        rows_to_print = self.load(metal) if num_rows is None else self.load(metal)[:num_rows]
        print(f"\nTotal energies for {metal} (eV):\n")
        print(f"{'Surface':<10} | {'Total Energy':>15}")
        print("-" * 30)
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>15.8f}")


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
                data.append([surface.strip(), float(value.strip())])    def load(self, metal):
        path = os.path.join(self.folder_path, f"{metal}_normalized_absolute_error.dat")
        data = []
        with open(path, "r") as f:
            lines = f.readlines()
            for line in lines[1:]:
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
        for row in rows_to_print:
            surface, value = row
            print(f"{surface:<10} | {value:>35.8f}")


class Bounds(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Bounds"
        super().__init__(str(base_path))

    def load(self, metal):
        path = os.path.join(self.folder_path, f"MAE_{metal}.dat")
        data = []
        with open(path, "r") as f:
            lines = f.readlines()
            for line in lines[1:]:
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


class EpsilonDat(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Epsilon_dat"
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


class SurfaceEnergy(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Surface_energy"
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


class SurfaceEnergyPredicted(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Surface_energy_predicted"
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

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nPredicted surface energies for {metal} (meV/Å^2):\n")
        print(f"{'Surface (hkl)':<10} | {'Predicted Energy':>18}")
        print("-" * 32)
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>18.6f}")


class SurfaceEnergyPredictedAll(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Surface_energy_predicted_all_surfaces"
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

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nPredicted surface energies for {metal} (all surfaces) (meV/Å^2):\n")
        print(f"{'Surface (hkl)':<12} | {'Predicted Energy':>18}")
        print("-" * 34)
        for surface, value in rows_to_print:
            print(f"{surface:<12} | {value:>18.6f}")


class TotalEnergy(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Total_energy"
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


class TotalEnergyPredicted(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Total_energy_predicted"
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

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nPredicted total energies for {metal} (eV):\n")
        print(f"{'Surface':<10} | {'Predicted Energy':>18}")
        print("-" * 32)
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>18.8f}")


class TotalEnergyPredictedAll(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_root = Path(PureEpsilon.__file__).parent
            base_path = Path.cwd() / "Necessary_files" / "Total_energy_predicted_all_surfaces"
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

    def print_table(self, metal, num_rows=None):
        data = self.load(metal)
        rows_to_print = data if num_rows is None else data[:num_rows]
        print(f"\nPredicted total energies for {metal} (all surfaces) (eV):\n")
        print(f"{'Surface':<10} | {'Predicted Energy':>18}")
        print("-" * 32)
        for surface, value in rows_to_print:
            print(f"{surface:<10} | {value:>18.8f}")
