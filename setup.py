from setuptools import setup, Extension
from Cython.Build import cythonize
import os

def find_py_files(path):
    files_to_compile = []
    for root, dirs, files in os.walk(path):
        for file in files:
            if file.endswith(".py") and file not in ["main.py", "__init__.py"]:
                files_to_compile.append(os.path.join(root, file))
    return files_to_compile

extensions = [
    Extension(
        name=file.replace(os.path.sep, ".")[:-3],
        sources=[file],
    )
    for file in find_py_files("poker")
]

setup(
    name="DeeperMind",
    ext_modules=cythonize(
        extensions,
        compiler_directives={'language_level': "3"},
        exclude_failures=True
    ),
)
