
from setuptools import setup, find_packages

setup(
    name="babytype",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pygame",
    ],
    entry_points={
        "console_scripts": [
            "babytype=babytype.__main__:main",
        ],
    },
)
