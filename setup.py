from setuptools import setup, find_packages

setup(
    name="PureEpsilon",
    version="0.1",
    packages=find_packages(),
    include_package_data=True,  # crucial to include non-Python files
    package_data={
        "PureEpsilon": [
            "Necessary_files/Absolute_SE_error/*.dat",
            "Necessary_files/Absolute_error_normalized/*.dat",
            "Necessary_files/Bounds/*.dat",
            "Necessary_files/Epsilon_dat/*.dat",
            "Necessary_files/Surface_energy/*.dat",
            "Necessary_files/Surface_energy_predicted/*.dat",
            "Necessary_files/Surface_energy_predicted_all_surfaces/*.dat",
            "Necessary_files/Total_energy/*.dat",
            "Necessary_files/Total_energy_predicted/*.dat",
            "Necessary_files/Total_energy_predicted_all_surfaces/*.dat",
        ],
    },
    install_requires=[
        "numpy",
        # add any other dependencies here
    ],
    python_requires=">=3.8",
)
