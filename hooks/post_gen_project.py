"""Post-generation hook: remove optional files based on cookiecutter choices."""

import os
import shutil

if "{{ cookiecutter.include_example_fasta }}" != "yes":
    shutil.rmtree("examples", ignore_errors=True)
