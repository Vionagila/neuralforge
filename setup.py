from setuptools import setup, find_packages

setup(
    name="neuralforge",
    version="1.0.0",
    description="AI Model Training Pipeline Platform",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Vionagila",
    url="https://github.com/Vionagila/neuralforge",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
    install_requires=[
        "pydantic>=2.0",
        "rich>=13.0",
        "click>=8.0",
        "uvicorn>=0.23.0",
        "fastapi>=0.100.0",
        "pandas>=2.0",
        "numpy>=1.24",
    ],
    extras_require={
        "dev": ["pytest>=7.0", "pytest-asyncio>=0.21", "ruff>=0.1.0"],
    },
    entry_points={
        "console_scripts": [
            "neuralforge=neuralforge.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Programming Language :: Python :: 3.10",
    ],
    keywords=["ai", "machine-learning", "training-pipeline", "mimo", "xiaomi"],
)
