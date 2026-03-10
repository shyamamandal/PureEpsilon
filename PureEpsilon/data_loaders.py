# PureEpsilon/data_loaders.py
import os
from .base_loader import BaseDataLoader

class AbsoluteSEError(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Absolute_SE_error")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_absolute_SE_error.dat")


class AbsoluteErrorNormalized(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Absolute_error_normalized")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_normalized_absolute_error.dat")


class Bounds(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Bounds")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"MAE_{metal}.dat")


class EpsilonDat(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Epsilon_dat")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"Epsilon_Cons_{metal}.dat")


class SurfaceEnergy(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Surface_energy")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_SE.dat")


class SurfaceEnergyPredicted(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Surface_energy_predicted")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_SE.dat")


class SurfaceEnergyPredictedAll(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Surface_energy_predicted_all_surfaces")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_SE_all.dat")


class TotalEnergy(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Total_energy")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_E.dat")


class TotalEnergyPredicted(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Total_energy_predicted")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_E.dat")


class TotalEnergyPredictedAll(BaseDataLoader):
    def __init__(self, base_path=None):
        if base_path is None:
            package_dir = os.path.dirname(os.path.abspath(__file__))
            base_path = os.path.join(package_dir, "../NecessaryFiles/Total_energy_predicted_all_surfaces")
        super().__init__(base_path)

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_E_all.dat")    def __init__(self):
        super().__init__("NecessaryFiles/Surface_energy")

    def load(self, metal):
        return self.load_file(f"{metal}_SE.dat")


class SurfaceEnergyPredicted(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Surface_energy_predicted")

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_SE.dat")


class SurfaceEnergyPredictedAll(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Surface_energy_predicted_all_surfaces")

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_SE_all.dat")


class TotalEnergy(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Total_energy")

    def load(self, metal):
        return self.load_file(f"{metal}_E.dat")


class TotalEnergyPredicted(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Total_energy_predicted")

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_E.dat")


class TotalEnergyPredictedAll(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Total_energy_predicted_all_surfaces")

    def load(self, metal):
        return self.load_file(f"{metal}_predicted_E_all.dat")
