# setup.py
from setuptools import setup, find_packages





with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name = "cencalang-tts",
    version = "1.0.0",
    author = "Rodolfo Casan",
    author_email = "contact.christcastr@gmail.com",
    description = "Librería de text-to-speech con streaming y guardado local opcional usando edge-tts",
    long_description = long_description,
    long_description_content_type = "text/markdown",
    url = "https://github.com/rodolfocasan/cencalang_tts",
    packages = find_packages(),
    classifiers = [
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires = ">=3.7",
    install_requires = [
        "edge-tts>=7.2.7",
    ],
    extras_require = {
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
        ],
    },
)