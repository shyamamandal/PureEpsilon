from importlib.resources import files
from pathlib import Path
import shutil
from ase.io import read
from ase.visualize import view


class POSCARManager:
    def __init__(self, subfolder="POSCAR_files"):
        """
        subfolder: 'POSCAR_files' or 'POSCAR_epsilon'
        """
        self.base_path = files("PureEpsilon.Necessary_files") / subfolder

    # -------------------------------
    # 🔍 INTERNAL HELPERS
    # -------------------------------
    def _metal_path(self, metal):
        path = self.base_path / metal
        if not path.is_dir():
            raise FileNotFoundError(f"Metal folder not found: {metal}")
        return path

    def list_all(self, metal):
        """List all POSCAR files including bulk and facets"""
        path = self._metal_path(metal)
        return sorted(path.glob("POSCAR*"))

    def list_facets(self, metal):
        """List only POSCAR_{hkl}"""
        path = self._metal_path(metal)
        return sorted(path.glob("POSCAR_*"))

    # -------------------------------
    # 👀 VISUALIZATION
    # -------------------------------
    def visualize_all(self, metal):
        for poscar in self.list_all(metal):
            print(f"Visualizing: {poscar.name}")
            view(read(poscar))

    def visualize_facet(self, metal, hkl):
        file = self.base_path / metal / f"POSCAR_{hkl}"
        if not file.exists():
            raise FileNotFoundError(file)
        print(f"Visualizing: {file.name}")
        view(read(file))

    def visualize_bulk(self, metal):
        file = self.base_path / metal / "POSCAR_bulk"
        if not file.exists():
            raise FileNotFoundError(file)
        print(f"Visualizing: {file.name}")
        view(read(file))

    # -------------------------------
    # 📂 COPY FUNCTIONALITY
    # -------------------------------
    def copy_poscar(self, metal, hkl=None, destination="."):
        """
        Copy POSCAR to destination.
        - hkl=None → copy bulk
        - hkl=111 → copy POSCAR_111
        """
        destination = Path(destination)
        destination.mkdir(parents=True, exist_ok=True)

        if hkl is None:
            src = self.base_path / metal / "POSCAR_bulk"
        else:
            src = self.base_path / metal / f"POSCAR_{hkl}"

        if not src.exists():
            raise FileNotFoundError(src)

        dst = destination / "POSCAR"
        shutil.copy(src, dst)

        print(f"Copied {src.name} → {dst}")

    # -------------------------------
    # ⚙️ JOB DIRECTORY CREATION
    # -------------------------------
    def create_job_structure(self, metal, hkls=None, include_bulk=True):
        """
        Create directory structure like:

        ./Cu/
            bulk/POSCAR
            111/POSCAR
            100/POSCAR
        """
        metal_dir = Path(metal)
        metal_dir.mkdir(exist_ok=True)

        # ---- Bulk ----
        if include_bulk:
            bulk_src = self.base_path / metal / "POSCAR_bulk"
            if bulk_src.exists():
                bulk_dir = metal_dir / "bulk"
                bulk_dir.mkdir(exist_ok=True)

                shutil.copy(bulk_src, bulk_dir / "POSCAR")
                print(f"Created {bulk_dir}/POSCAR")

        # ---- Facets ----
        if hkls is None:
            # auto-detect all
            facet_files = self.list_facets(metal)
        else:
            facet_files = [
                self.base_path / metal / f"POSCAR_{hkl}"
                for hkl in hkls
            ]

        for file in facet_files:
            if not file.exists():
                print(f"Skipping missing: {file}")
                continue

            hkl = file.name.split("_")[1]
            hkl_dir = metal_dir / hkl
            hkl_dir.mkdir(exist_ok=True)

            shutil.copy(file, hkl_dir / "POSCAR")
            print(f"Created {hkl_dir}/POSCAR")

    def create_job_structure_epsilon(self, metal):
        """
        Automatically create job folders for ALL POSCAR files:
    
        Example:
        ./Cu/
            100/POSCAR
            110/POSCAR
            111/POSCAR
            111_5/POSCAR
            ...
            bulk/POSCAR
        """
        import shutil
        from pathlib import Path

        metal_path = self._metal_path(metal)

        # Create main metal directory
        base_dir = Path(metal)
        base_dir.mkdir(exist_ok=True)
    
        poscar_files = sorted(metal_path.glob("POSCAR*"))

        if not poscar_files:
            raise FileNotFoundError(f"No POSCAR files found for {metal}")

        for file in poscar_files:
            name = file.name.replace("POSCAR_", "")

            # Handle bulk
            if file.name == "POSCAR_bulk":
                folder_name = "bulk"
            else:
                folder_name = name  # keeps 111, 111_5, etc.

            target_dir = base_dir / folder_name
            target_dir.mkdir(exist_ok=True)

            shutil.copy(file, target_dir / "POSCAR")

            print(f"Created {target_dir}/POSCAR")
