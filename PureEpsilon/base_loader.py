import os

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

                if len(parts) >= 3:
                    key = (int(parts[0]), int(parts[1]))
                    value = float(parts[2])
                    self.data[key] = value
                elif len(parts) >= 2:
                    self.data[parts[0]] = float(parts[1])
        return self.data

    def get_value(self, key1, key2=None):
        if key2 is not None:
            return self.data.get((key1, key2), None)
        return self.data.get(key1, None)

    def get_all_hkls(self):
        return list(self.data.keys())
