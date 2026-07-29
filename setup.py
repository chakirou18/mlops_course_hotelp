from setuptools import setup, find_packages

with open("requirements.txt") as f: 
    requirements = f.read().splitlines()
setup(
    name="mlops_hotel_project",
    version="0.1",
    author="Chakirou",
    packages=find_packages(),
    install_requires =requirements
)
