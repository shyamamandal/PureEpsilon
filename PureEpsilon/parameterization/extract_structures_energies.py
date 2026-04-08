import os
from ase.io import read, write

# --- Configuration ---
root_dir = "."                       # Root folder to search
output_folder = "extracted_data"     # Where all outputs go
os.makedirs(output_folder, exist_ok=True)

# --- Recursive search ---
for subdir, _, files in os.walk(root_dir):
    if "OUTCAR" in files:
        outcar_path = os.path.join(subdir, "OUTCAR")
        folder_name = os.path.basename(subdir) or "root"

        # Output JSON path
        json_file = os.path.join(output_folder, f"{folder_name}.json")

        try:
            # Read only the last frame (final structure)
            structure = read(outcar_path, index=-1, format="vasp-out")

            # Write directly to JSON database
            write(json_file, structure, format="json")
            print(f"Saved JSON: {json_file}")

        except Exception as e:
            print(f"Failed to process {outcar_path}: {e}")
