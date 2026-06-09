from setuptools import setup, find_packages

setup(
    name="music-converter",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pydub>=0.25.1",
    ],
    entry_points={
        "console_scripts": [
            "music-converter=src.main:main",
        ],
    },
)
