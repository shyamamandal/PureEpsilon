# PureEpsilon

PureEpsilon is a Python package for investigating the **stability of pure metals** using physics-based approaches. It provides some useful tools which can compute and analyze quantities such as **total energy**, **surface energies**, **Wulff shapes**, and so on. These are essential for understanding material stability and its connection to catalytic activity.

Currently supported metals are pure metals but we are in the process of extending this to alloys also:

* **3d series**: Ti → Cu
* **4d series**: Zr → Ag
* **5d series**: Hf → Au

---

## Installation

you can clone the repository and install the package:

```bash
git clone https://github.com/shyamamandal/PureEpsilon.git
cd PureEpsilon
pip install .
or
pip install -e .
```

Alternatively, install dependencies separately if needed:

```bash
pip install -r requirements.txt
```

---

## Usage

Here is a basic example one by one:

The DFT calculated total energies using beef-vdW functionals can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- DFT Calculated Total Energy (eV) using beef-vdW Functional ---")
print(PureEpsilon.available_metals_total_energy()) # Shows the available metals
PureEpsilon.show_total_energy("Re")  # Replace "Re" with any metal you want from the available one
```

The DFT calculated surface energies using beef-vdW functionals can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- DFT calculated Surface Energy (meV/Å²) using beef-vdW Functional ---")
print(PureEpsilon.available_metals_surface_energy()) # Shows the available metals
PureEpsilon.show_surface_energy("Pt")  # Replace "Pt" with any metal you want from the available one
```

The epsilon-predicted total energies of the training sets can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- Predicted Total Energy (eV) ---")
print(PureEpsilon.available_metals_predicted_total_energy()) # Shows the available metals
PureEpsilon.show_predicted_total_energy("Os") # Replace "Os" with any metal you want from the available one
```

The epsilon-predicted surface energies of the training sets can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- Predicted Surface Energy (meV/Å²) ---")
print(PureEpsilon.available_metals_predicted_surface_energy()) # Shows the available metals
PureEpsilon.show_predicted_surface_energy("Pd")  # Replace "Pd" with any metal you want from the available one
```

The normalized error of the DFT calculated and epsilon-predicted total energies of the training sets can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- Normalized Absolute Total Energy Error (per atom in meV) ---")
print(PureEpsilon.available_metals_normalized_absolute_SE_error()) # Shows the available metals
PureEpsilon.show_normalized_absolute_SE_error("Cu")  # Replace "Cu" with any metal you want from the available one
```

The error of the DFT calculated and epsilon-predicted surface energies of the training sets can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- Absolute Surface Energy Error (meV/Å²) ---")
print(PureEpsilon.available_metals_absolute_SE_error()) # Shows the available metals
PureEpsilon.show_absolute_SE_error("Au")  # Replace "Au" with any metal you want from the available one
```

The epsilon-predicted total energies of a whole range of surfaces from unique 100 to 555 facets can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- Predicted Total Energy (All Surfaces) (eV) ---")
print(PureEpsilon.available_metals_total_energy_predicted_all_surfaces()) # Shows the available metals
PureEpsilon.show_total_energy_predicted_all_surfaces("Ir")  # Replace "Ir" with any metal you want from the available one
```

The epsilon-predicted surface energies of a whole range of surfaces from unique 100 to 555 facets can be obtained using the following setup.

```python
import PureEpsilon

print("\n--- Predicted Surface Energy of 100 to 555 Unique Surfaces ((meV/Å²)) ---")
print(PureEpsilon.available_metals_surface_energy_predicted_all_surfaces()) # Shows the available metals
PureEpsilon.show_surface_energy_predicted_all_surfaces("Rh")  # Replace "Rh" with any metal you want from the available one
```

The epsilon-parameters can be printed based on the coordination environment using the following setup.

```python
import PureEpsilon

print("\n--- Epsilon Data in eV ---")
print(PureEpsilon.available_metals_epsilon()) # Shows the available metals
PureEpsilon.show_epsilon("Ti")  # Replace "Ti" with any metal you want from the available one
```

The the bounds along with the mean absolute errors can be obtained using the following setup where the most useful bound can also be extracted.

```python
import PureEpsilon

print("\n--- Bounds / MAE ---")
print(PureEpsilon.available_metals_bounds())  # List all metals with bound MAE data
PureEpsilon.show_bounds("Au")                # Show all bounds and MAE for Au (replace based on the requirements)
PureEpsilon.show_min_mae("Au")              # Show the minimum MAE and corresponding bounds of the metal Au (replace based on the requirements)
```

The sample structure files (POSCARs) can be accessed using the following setup.

```python
import PureEpsilon

print("\n--- Prints all the available metals within POSCAR file ---")
print(PureEpsilon.available_metals_poscar()) # Shows the available metals

print("\n--- Visualize a specific surface facet or bulk ---")
PureEpsilon.visualize_poscar("Zr", hkl="111") # Visualize Zr 111 surface facet (replace metal based on the requirements)
PureEpsilon.visualize_poscar("W")  # Visualize W bulk (3*3*3) structure (replace metal based on the requirements)

print("\n--- Copy a specific POSCAR to current folder ---")
PureEpsilon.copy_poscar("V", hkl="100") # Get the V 100 POSCAR in the current folder (replace metal based on the requirements)

print("\n--- Visualize all POSCARs of a metal ---")
PureEpsilon.visualize_all_poscars("Ni") # Visualize all Ni sample POSCARs (replace metal based on the requirements)

print("\n--- Create organized directory for epsilon parameterization POSCARs ---")
PureEpsilon.create_job_structure_epsilon("Ru") # Create folder for job submission related to the epsilon parameterization (replace metal based on the requirements)
```

Once directory is created go to the folder and compute energy using the relevent method such as DFT (VASP or QE can compute the energies). The DFT calculated energies could be provided for the parameterization which could do the same thing what the package is supposed to do.
If user is supposed to get the relevant information using different setting of the DFT calculations for the comparison of the relevant properties then it's highly recommended. Otherwise, the relevant comparative informations can be obtained using the stored epsilon parameters also.

The package can be used for the prediction of total energy of any systems and it can be obtained using the following setup where the structure file is available in the directory or specific directory. The considered forms of structure files are POSCAR, CONTCAR and xyz format. We are working on including more types of structure files. This can be used for the prediction of total energy of single as weel as multiple files and save the output in the working directory.

```python
import os
import PureEpsilon
from PureEpsilon.coordination import compute_cn_matrix, cn_matrix_as_array
from PureEpsilon.energy_predictor import predict_structure_energy, predict_multiple_structures

cn_counts = compute_cn_matrix("POSCAR") # Can give the coordination number information of the structure file POSCAR
cn_array = cn_matrix_as_array("CONTCAR") # Can give the coordination number information of the structure file POSCAR in array format

print(cn_counts)
print(cn_array)

print("\n--- Compute Total Energy of the System in eV ---")
energy = predict_structure_energy("POSCAR") # Predicts total energy of the file in eV unit
print(f"Predicted energy: {energy:.4f} eV")

folder = "." # The folder where multiple structures are present
file_list = [os.path.join(folder, f) for f in os.listdir(folder)
             if f.lower() in ["poscar","contcar"] or f.endswith(".xyz")]

results = predict_multiple_structures(file_list)
print(results)
```

The multiple files will create files with stored predicted total energies as E_cons_{file}.dat.

In the case of multiple xyz files we can compute the total energies and the predicted total energies can be saved in a .dat file with structure names number of atoms and predicted total energies using the following setup
At first coordination matrix is matched with the number of atoms once it matches it compute the total energies.

```python
import os
import numpy as np
from ase.io import read

import PureEpsilon
from PureEpsilon.coordination import cn_matrix_as_array
from PureEpsilon.energy_predictor import predict_structure_energy

folder = "."

results = []

for file in os.listdir(folder):
    if file.endswith(".xyz"):
        filepath = os.path.join(folder, file)

        try:
            atoms = read(filepath)
            num_atoms = len(atoms)

            cn_array = np.array(cn_matrix_as_array(filepath))
            cn_sum = np.sum(cn_array)

            if np.isclose(cn_sum, num_atoms):
                energy = predict_structure_energy(filepath)

                results.append((file, num_atoms, energy))

                print(f"{file} | atoms={num_atoms} | energy={energy:.4f}")

            else:
                print(f"Skipped {file} (CN mismatch)")

        except Exception as e:
            print(f"Error processing {file}: {e}")

results.sort(key=lambda x: x[1])

output_file = "energy_vs_atoms.dat"

with open(output_file, "w") as f:
    f.write("# file   num_atoms   energy(eV)\n")
    for file, natoms, energy in results:
        f.write(f"{file}   {natoms}   {energy:.6f}\n")

print(f"\n Saved results to {output_file}")
```

The package can be used for the prediction of surface energy of any surface structures and it can be obtained using the following setup where the structure file is available in the directory or specific directory. The considered forms of structure files are POSCAR, CONTCAR and xyz format. We are working on including more types of structure files. This can be used for the prediction of surface energy of single as weel as multiple files and save the output in the working directory.

```python
import os
import PureEpsilon
from PureEpsilon.surface_energy_predictor import predict_surface_energy, predict_multiple_surface_energies

print("\n--- Compute Surface Energy of the System in eV/Å² ---")
gamma = predict_surface_energy("POSCAR") # The file name can be changed based on the requirements.
print("Surface Energy:", gamma, "eV/Å²")

folder = "." # The folder where multiple structures are present
file_list = [os.path.join(folder, f) for f in os.listdir(folder)
             if f.lower() in ["poscar","contcar"] or f.endswith(".xyz")]

results = predict_multiple_surface_energies(file_list)
print(results)
```

The multiple files will create files with stored predicted surface energies as surface_energy_{file}.dat.

The package can be used for obtaining metal particle shapes by using following setup. After this user should consider {Metal}_wulff.xyz as the relevant xyz of the metal particle shape. The {Metal}_wulff_temp.xyz consider Au as a metal all the cases and 4.00 angstrom as default lattice constant. However, it has been fixed where {Metal}_wulff.xyz consider actual lattice constant of the considered metal which were obained using beef-vdW function considering equation of states method.

```python
import PureEpsilon

# Default consider 1000 atoms
PureEpsilon.generate_wulff_shape("Pt") # Consider calculated surface energies

# User overrides number of atoms
PureEpsilon.generate_wulff_shape("Au", natoms=1500) # Consider calculated surface energies but only upto 320 facet

# Predicted surface energies
PureEpsilon.generate_wulff_shape("Pd", natoms=2500, source="predicted") # Consider predicted surface energies upto 544 facet hence more robust
```

To get a range of Wulff shape using calculated or predicted use the following setup. This will generate the structure files with relevant Wulff shape and there will be csv file with all the analyzed data such as total urface energy, average surface energy, volume, number of corners and edge length. These will be available at {metal}_analysis.csv file.

```python
import PureEpsilon

PureEpsilon.generate_wulff_shape_range("Pt", 10, 100) # Uses calculated (DFT-based) surface energies by default
PureEpsilon.generate_wulff_shape_range("Pd", 10, 200, source="predicted") # Uses developed-predicted surface energies
```

---

## Visualizations

The parameterized epsilon values of the physics-based model can be visualized for each metals separately as follows.

```python
import PureEpsilon

PureEpsilon.plot("epsilon", "Rh") # Change metal based on the requirements
```

In the case of multiple epsilon visualization we can use the following setup for selected ones and all together. I suggest consider metals selectively for the betterer comparison. The selected metals can be extended or reduced also.

```python
import PureEpsilon

PureEpsilon.plot("epsilon_multi", metals=["Pt", "Au", "Ni", "Ti", "V"]) # Change based on the metals

PureEpsilon.plot("epsilon_multi", metals="all")
```

The parity plot of DFT calculated total energis and epsilon-scheme model predicted total energies can be visualized using the following setup.

```python
import PureEpsilon

PureEpsilon.plot("energy_parity") # Gives parity plot with MAE of all metals available in the package

PureEpsilon.plot("energy_parity", metals="Pt") # Gives parity plot of the desired metal with MAE

PureEpsilon.plot("energy_parity", metals=["Pt", "Au", "Ni"]) # Gives parity plot of the desired metals with MAE
```

The same parity plot on a **per-atom** basis (total energies divided by the number of atoms in each model, with the MAE reported in meV/atom and a per-metal MAE breakdown box) can be visualized using the following setup.

```python
import PureEpsilon

PureEpsilon.plot("energy_parity_per_atom") # Gives per-atom parity plot with MAE of all metals available in the package

PureEpsilon.plot("energy_parity_per_atom", metals="Pt") # Gives per-atom parity plot of the desired metal with MAE

PureEpsilon.plot("energy_parity_per_atom", metals=["Pt", "Au", "Ni"]) # Gives per-atom parity plot of the desired metals with MAE
```

The parity plot of DFT calculated surface energis and epsilon-scheme model predicted surface energies can be visualized using the following setup.

```python
import PureEpsilon

# All metals
PureEpsilon.plot("surface_energy_parity")

# Single metal
PureEpsilon.plot("surface_energy_parity", metals="Pt")

# Multiple metals
PureEpsilon.plot("surface_energy_parity", metals=["Pt", "Au", "Ni"])
```

The same surface-energy parity plot, but with the MAE of each individual metal shown inside the plot (a per-metal breakdown box, in meV/Å²) instead of a single overall MAE, can be visualized using the following setup.

```python
import PureEpsilon

# All metals
PureEpsilon.plot("surface_energy_parity_per_metal")

# Single metal
PureEpsilon.plot("surface_energy_parity_per_metal", metals="Pt")

# Multiple metals
PureEpsilon.plot("surface_energy_parity_per_metal", metals=["Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu"])
```

---

## Features

* Access and predict **total energies** of metallic systems
* Access and predict **surface energies** for different facets
* Generate **Wulff shapes** for supported metals using calculated and predicted surface energies
* The material stability can be explained

---

## Data and Structures

This physics-based model includes parameterized bond associated values related to coordination numbers, which can be extended further for the prediction of relevant properties:

* The data can be accessed programmatically
* Data can be extracted for analysis
* The relevant structures can be visualized using ASE

---

## Parameters

* `metal` *(str)*: Element symbol (e.g., `"Pt"`, `"Au"`)
* `source` *(str, optional)*:

  * `"dft"` (default) → Uses DFT-calculated data
  * `"predicted"` → Uses model-predicted surface energies

---

## Output

Depending on the function used as mentioned above, this can generate:

* Atomic structure files (e.g., `.xyz`)
* Wulff shape visualizations
* Energy-related information for the analysis of material stability

---

## Applications

* Material stability analysis
* Surface science studies
* Catalysis research
* Nanoparticle shape prediction

---

## Notes

* Ensure all dependencies (ASE, NumPy, WulffPack, etc.) are installed properly
* Supported metals are currently limited to 3d, 4d, and 5d-based pure metals

---

## Citation

If you use this, please cite:
Shyama Charan Mandal, Frank Abild-Pedersen, A Physics Informed Model for the Prediction of Surface Energies and the Shape of Metal Particles, iScience 2026, 29, 114430. (Link: 10.1016/j.isci.2025.114430)
