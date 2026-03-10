# PureEpsilon/base_loader.py
import os  # <-- this is required

class BaseDataLoader:
    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.data = {}

    def load_file(self, file_name):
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
        return self.data.get(hkl, None)

    def get_all_hkls(self):
        return list(self.data.keys())
