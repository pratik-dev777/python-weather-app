from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="weather-app",
    version="1.0.0",
    author="Pratik Dev777",
    author_email="your-email@example.com",
    description="A simple weather application with voice announcements",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/pratik-dev777/railway-project-webAPP",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
    install_requires=[
        "requests>=2.31.0",
        "pyttsx3>=2.90",
        "python-dotenv>=1.0.0",
    ],
)
