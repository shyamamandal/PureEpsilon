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
        """List only POSCAR_{hkl} files (not bulk)"""
        path = self._metal_path(metal)
        return sorted(path.glob("POSCAR_*"))

    # -------------------------------
    # 👀 VISUALIZATION
    # -------------------------------
    def visualize_all(self, metal):
        """Visualize all POSCAR files including bulk"""
        for poscar in self.list_all(metal):
            print(f"Visualizing: {poscar.name}")
            view(read(poscar))

    def visualize_facet(self, metal, hkl):
        """Visualize specific POSCAR_{hkl}"""
        file = self.base_path / metal / f"POSCAR_{hkl}"
        if not file.exists():
            raise FileNotFoundError(file)
        print(f"Visualizing: {file.name}")
        view(read(file))

    def visualize_bulk(self, metal):
        """Visualize POSCAR_bulk"""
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
        - hkl='111' → copy POSCAR_111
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
        Create job directories for selected facets and optionally bulk.

        Example:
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
            facet_files = self.list_facets(metal)
        else:
            facet_files = [self.base_path / metal / f"POSCAR_{hkl}" for hkl in hkls]

        for file in facet_files:
            if not file.exists():
                print(f"Skipping missing: {file}")
                continue

            hkl = file.name.split("_")[1]
            hkl_dir = metal_dir / hkl
            hkl_dir.mkdir(exist_ok=True)
            shutil.copy(file, hkl_dir / "POSCAR")
            print(f"Created {hkl_dir}/POSCAR")

    # -------------------------------
    # ⚡ EPSILON JOB CREATION
    # -------------------------------
    def create_job_structure_epsilon(self, metal):
        """
        Create job folders for epsilon calculations including only specific POSCARs:

        Whitelist:
        POSCAR_100, POSCAR_110, POSCAR_111, POSCAR_111_5,
        POSCAR_210, POSCAR_211, POSCAR_221,
        POSCAR_310, POSCAR_311, POSCAR_320,
        POSCAR_bulk
        """
        whitelist = [
            "POSCAR_100", "POSCAR_110", "POSCAR_111", "POSCAR_111_5",
            "POSCAR_210", "POSCAR_211", "POSCAR_221",
            "POSCAR_310", "POSCAR_311", "POSCAR_320",
            "POSCAR_bulk"
        ]

        metal_path = self._metal_path(metal)

        # Create main metal directory
        base_dir = Path(metal)
        base_dir.mkdir(exist_ok=True)

        for name in whitelist:
            src = metal_path / name
            if not src.exists():
                print(f"Skipping missing: {src}")
                continue

            # Determine folder name
            folder_name = "bulk" if name == "POSCAR_bulk" else name.replace("POSCAR_", "")

            target_dir = base_dir / folder_name
            target_dir.mkdir(exist_ok=True)

            shutil.copy(src, target_dir / "POSCAR")
            print(f"Created {target_dir}/POSCAR")
