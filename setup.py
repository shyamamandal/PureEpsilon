from setuptools import setup, find_packages

setup(
    name="PureEpsilon",
    version="0.1",
    packages=find_packages(),
    include_package_data=True,
    package_data={
        "PureEpsilon": ["Necessary_files/**/*"],
    },
    install_requires=[
        "ase>=3.23",
        "wulffpack>=0.9",
        "numpy>=1.24",
        "matplotlib>=3.7",
        "importlib_resources; python_version<'3.9'"
    ],
    python_requires=">=3.8",
    description="PureEpsilon: Surface energy and Wulff shape package",
    author="Shyama Charan Mandal",
    url="https://github.com/shyamamandal/PureEpsilon"
)
