from setuptools import setup, find_packages

setup(
    name="PureEpsilon",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,  # ensures MANIFEST.in files are included
    package_data={
        # include all files in Necessary_files folder
        "PureEpsilon": ["Necessary_files/**/*.dat"],
    },
    install_requires=[
        "numpy",
        # add any other dependencies here
    ],
    python_requires=">=3.8",
)
