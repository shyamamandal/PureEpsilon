# PureEpsilon/data_loaders.py

from .base_loader import BaseDataLoader
import os

class AbsoluteSEError(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Absolute_SE_error")

    def load(self, metal):
        return self.load_file(f"{metal}_absolute_SE_error.dat")


class AbsoluteErrorNormalized(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Absolute_error_normalized")

    def load(self, metal):
        return self.load_file(f"{metal}_absolute_error_normalized.dat")


class Bounds(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Bounds")

    def load(self, metal):
        return self.load_file(f"{metal}_bounds.dat")


class EpsilonDat(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Epsilon_dat")

    def load(self, metal):
        return self.load_file(f"{metal}_epsilon.dat")


class SurfaceEnergy(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Surface_energy")

    def load(self, metal):
        return self.load_file(f"{metal}_surface_energy.dat")


class SurfaceEnergyPredicted(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Surface_energy_predicted")

    def load(self, metal):
        return self.load_file(f"{metal}_surface_energy_predicted.dat")


class SurfaceEnergyPredictedAll(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Surface_energy_predicted_all_surfaces")

    def load(self, metal):
        return self.load_file(f"{metal}_surface_energy_predicted_all.dat")


class TotalEnergy(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Total_energy")

    def load(self, metal):
        return self.load_file(f"{metal}_total_energy.dat")


class TotalEnergyPredicted(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Total_energy_predicted")

    def load(self, metal):
        return self.load_file(f"{metal}_total_energy_predicted.dat")


class TotalEnergyPredictedAll(BaseDataLoader):
    def __init__(self):
        super().__init__("NecessaryFiles/Total_energy_predicted_all_surfaces")

    def load(self, metal):
        return self.load_file(f"{metal}_total_energy_predicted_all.dat")
