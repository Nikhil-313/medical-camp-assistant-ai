#!/usr/bin/env python3
"""Setup configuration for MediRepo package."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="medirepo",
    version="1.0.0",
    author="Nikhil Akkenapally",
    author_email="akkenapallynikhil313@gmail.com",
    description="AI-powered Medical Camp Assistant with Telugu Heritage Preservation",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/medirepo",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: GNU Affero General Public License v3 or later (AGPLv3+)",
        "Operating System :: OS Independent",
        "Intended Audience :: Healthcare Industry",
        "Topic :: Office/Business :: Healthcare",
    ],
    python_requires=">=3.9",
    install_requires=[
        "streamlit>=1.28.0",
        "pandas>=2.0.0",
        "plotly>=5.17.0",
        "scikit-learn>=1.3.0",
        "textblob>=0.17.0",
        "python-dateutil>=2.8.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
)
