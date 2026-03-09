from setuptools import setup, find_packages

setup(
    name="PureEpsilon",  # Package name
    version="0.1.0",     # Initial version
    author="Shyama Charan Mandal",
    author_email="smandal@stanford.edu",
    description="A Python package for analyzing surface and total energy data of metals",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/shyamamandal/PureEpsilon",
    packages=find_packages(),  # Automatically find packages under PureEpsilon/
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.23",
        "matplotlib>=3.7"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    include_package_data=True,  # Include README, LICENSE, and data if MANIFEST.in is present
)
