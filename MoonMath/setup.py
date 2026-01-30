from setuptools import setup, find_packages

setup(
    name="MoonMath",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        'numpy',
        'astropy',
    ],
    author="Gemini Visionary",
    description="A physics engine for Earth-Moon lunar transit calculations.",
)