"""Setup configuration for SmartOrderResolver."""

from setuptools import setup, find_packages


with open("requirements.txt", "r") as f:
    requirements = [
        line.strip()
        for line in f.readlines()
        if line.strip() and not line.startswith("#")
    ]

setup(
    name="smart-order-resolver",
    version="1.0.0",
    description=(
        "Intelligent complaint resolution system "
        "for e-commerce order management"
    ),
    author="SmartOrderResolver Team",
    python_requires=">=3.8,<3.10",
    packages=find_packages(exclude=["tests", "tests.*"]),
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest==6.2.2",
            "pytest-cov==2.11.1",
            "responses==0.12.1",
            "flake8==3.8.4",
        ],
    },
    entry_points={
        "console_scripts": [
            "smart-resolver=app.main:run",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3.8",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
)
