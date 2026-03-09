# PureEpsilon
Pure metals for understanding material Stability


Install in editable mode
pip install -e .


# PureEpsilon

PureEpsilon is a Python package to analyze **surface and total energies** for metals.
It supports absolute error, normalized error, bounds, epsilon values, and predicted energies.

## Installation

```bash
pip install .


from PureEpsilon.data_loaders import AbsoluteSEError

# Use default path (NecessaryFiles sibling folder)
abs_se = AbsoluteSEError()
abs_se.load("Pt")
print(abs_se.get_value("111"))

# Or, if you have a custom location for NecessaryFiles
abs_se_custom = AbsoluteSEError(base_path="/path/to/NecessaryFiles/Absolute_SE_error")
abs_se_custom.load("Pt")
