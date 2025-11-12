#!/usr/bin/env python3

from setuptools import setup

setup(
    name="pruebaqff",
    version="0.1.8",
    description="ECC2025",
    url="https://github.com/mauricio-alexis-casanova-valdenegro/pruebaqff",
    author="Mauricio Casanova",
    author_email="mauricio.casanova.v@gmail.com",
    license="Apache 2.0",
    packages=["pruebaqff"],
    package_dir={"pruebaqff"},
    include_package_data=True,
    install_requires=[
        "numpy",
        "scipy",
        "qiskit",
        "qiskit_ibm_runtime",
        "qiskit_aer",
        "pylatexenc",
        "matplotlib",
        "pandas",
        "qiskit_algorithms",
        "pyscf",
        "qiskit_nature",
        "qiskit_machine_learning",
        "qiskit_finance",
    ],
)

