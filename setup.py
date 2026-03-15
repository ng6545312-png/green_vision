from setuptools import find_packages, setup
from typing import List

# Constant for editable install flag
HYPHEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    '''
    This function will return the list of requirements from requirement.txt
    '''
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.strip() for req in requirements]

        # Hum '-e .' ko remove karte hain kyunki ye installation ke liye nahi hota
        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)
    
    return requirements

setup(
    name="forest",
    version="0.0.1",
    author="iNeuron",
    author_email="cloud@ineuron.ai",
    packages=find_packages(),
    install_requires=get_requirements('requirement.txt')
)