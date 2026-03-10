# sample_test_absolute_se_error.py
from PureEpsilon import AbsoluteSEError

metal = "Ti"  # choose any metal

loader = AbsoluteSEError()
loader.print_table(metal)  # prints full table neatly

# sample_test_absolute_error_normalized.py
from PureEpsilon import AbsoluteErrorNormalized

metal = "Cr"  # Choose any metal

loader = AbsoluteErrorNormalized()
loader.print_table(metal)  # prints all surfaces nicely

# sample_test_bounds.py
from PureEpsilon import Bounds

metal = "Fe"  # choose any metal

loader = Bounds()
loader.print_table(metal, num_rows=20)  # prints first 20 rows

# sample_test_epsilon_dat.py
from PureEpsilon import EpsilonDat

metal = "Ni"

loader = EpsilonDat()
loader.print_table(metal)

# sample_test_surface_energy.py
from PureEpsilon import SurfaceEnergy

metal = "Nb"

loader = SurfaceEnergy()
loader.print_table(metal)

# sample_test_surface_energy_predicted.py
from PureEpsilon import SurfaceEnergyPredicted

metal = "Tc"

loader = SurfaceEnergyPredicted()
loader.print_table(metal)

from PureEpsilon import SurfaceEnergyPredictedAll

metal = "Rh"

loader = SurfaceEnergyPredictedAll()
loader.print_table(metal)

from PureEpsilon import TotalEnergy

metal = "Ag"

loader = TotalEnergy()
loader.print_table(metal)

from PureEpsilon import TotalEnergyPredicted

metal = "Ta"

loader = TotalEnergyPredicted()
loader.print_table(metal)

from PureEpsilon import TotalEnergyPredictedAll

metal = "Re"

loader = TotalEnergyPredictedAll()
loader.print_table(metal)
