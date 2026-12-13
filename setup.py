
from setuptools import find_packages, setup
from typing import List


def get_requirements() -> List[str]:
    """
    Read project dependencies from requirements.txt.
    """

    requirement_list = []

    with open("requirements.txt", "r") as file:
        for line in file:
            requirement = line.strip()

            # Ignore empty lines and comments
            if requirement and not requirement.startswith("#"):
                if requirement != "-e .":
                    requirement_list.append(requirement)

    return requirement_list


setup(
    name="networksecurity",
    version="0.0.1",
    packages=find_packages(),
    install_requires=get_requirements(),
)
