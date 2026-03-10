class BaseDataLoader:
    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.data = {}

    def load_file(self, file_name, sep=None):
        path = os.path.join(self.folder_path, file_name)
        if not os.path.isfile(path):
            raise FileNotFoundError(f"{file_name} not found in {self.folder_path}")

        self.data = {}
        with open(path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split(sep)
                if len(parts) < 2:
                    continue
                self.data[parts[0].strip()] = float(parts[1].strip())
        return self.data
