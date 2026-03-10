from setuptools import setup, find_packages

setup(
    name="PureEpsilon",
    version="0.1",
    packages=find_packages(),
    include_package_data=True,  # include files listed in MANIFEST.in
    install_requires=[
        "numpy",
        "pathlib",
    ],
    python_requires=">=3.8",
)
