from setuptools import setup, find_packages

setup(
    name='python_project_template',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[],
    author='Your Name',
    description='A template for Python projects.',
    url='https://github.com/yourusername/python-project-template',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
)
