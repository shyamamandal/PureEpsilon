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
```

Alternatively, install dependencies separately if needed:

```bash
pip install -r requirements.txt
```

---

## Usage

Here is a basic example one by one:

```python
from PureEpsilon import PureEpsilon

# Generate Wulff shape using default (DFT) data
PureEpsilon.generate_wulff_shape("Pt")

# Generate Wulff shape using predicted surface energies
PureEpsilon.generate_wulff_shape("Pt", source="predicted")
```

---

## Features

* Compute **total energies** of metallic systems
* Access **surface energies** for different facets
* Generate **Wulff shapes** for supported metals
* Work with pre-built atomic structures and datasets

---

## Data and Structures

The package includes precomputed structures and associated data, which can be:

* Accessed programmatically
* Extracted for analysis
* Visualized using tools such as ASE

---

## Parameters

* `metal` *(str)*: Element symbol (e.g., `"Pt"`, `"Au"`)
* `source` *(str, optional)*:

  * `"dft"` (default) → Uses DFT-calculated data
  * `"predicted"` → Uses model-predicted surface energies

---

## Output

Depending on the function used, the package can generate:

* Atomic structure files (e.g., `.xyz`)
* Wulff shape visualizations
* Energy-related data for further analysis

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

If you use this package in your research, please cite:
Shyama Charan Mandal, Frank Abild-Pedersen, A Physics Informed Model for the Prediction of Surface Energies and the Shape of Metal Particles, iScience 2026, 29, 114430. (Link: 10.1016/j.isci.2025.114430)
