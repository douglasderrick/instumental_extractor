#!/usr/bin/env python3
"""
Setup script for Instrumental Extractor
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="instrumental-extractor",
    version="0.1.0",
    author="Personal Project",
    description="A simple Python script to extract instrumentals from audio files",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/instumental_extractor",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Multimedia :: Sound/Audio :: Analysis",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "instrumental-extractor=instrumental_extractor:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
) 