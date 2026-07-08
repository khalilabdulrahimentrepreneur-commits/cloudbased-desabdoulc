from setuptools import setup, find_packages

with open('README.md', 'r', encoding='utf-8') as fh:
    long_description = fh.read()

with open('requirements.txt', 'r', encoding='utf-8') as fh:
    requirements = [line.strip() for line in fh if line.strip()]

setup(
    name='weather-dashboard',
    version='1.0.0',
    description='A modern, responsive weather dashboard with real-time data from OpenWeatherMap API',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='DEVKHALIL (Khalil Abdulrahim), BAM',
    license='MIT',
    packages=find_packages(),
    python_requires='>=3.9',
    install_requires=requirements,
    entry_points={
        'console_scripts': [
            'weather-dashboard=main:app',
        ],
    },
)
