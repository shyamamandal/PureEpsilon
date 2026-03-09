# PureEpsilon/base_loader.py

import os

class BaseDataLoader:
    """
    Base class for loading data files with format:
    hkl   value
    Ignores empty lines and lines starting with '#'.
    """

    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.data = {}

    def load_file(self, file_name):
        """
        Load a file and store hkl → value mapping.
        """
        path = os.path.join(self.folder_path, file_name)
        if not os.path.isfile(path):
            raise FileNotFoundError(f"{file_name} not found in {self.folder_path}")

        self.data = {}
        with open(path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                if len(parts) < 2:
                    continue
                self.data[parts[0]] = float(parts[1])
        return self.data

    def get_value(self, hkl):
        """
        Get value for a specific hkl. Returns None if not found.
        """
        return self.data.get(hkl, None)

    def get_all_hkls(self):
        """
        Return a list of all available hkl surfaces.
        """
        return list(self.data.keys())
