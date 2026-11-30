# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFlake8Pyproject(PythonPackage):
    """Load flake8 configuration from pyproject.toml."""

    homepage = "https://github.com/john-hen/Flake8-pyproject"
    url = "https://github.com/john-hen/Flake8-pyproject/archive/refs/tags/1.2.4.tar.gz"

    license("MIT")

    version("1.2.4", sha256="9075bdd9712b03a9dad78652425081bbee63c9ad759bf9efb3a0eb1cd1b180c3")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-flit-core@3.4:", type="build")
    depends_on("py-flake8@5:", type=("build", "run"))
    depends_on("py-tomli", when="^python@:3.10", type=("build", "run"))
    depends_on("py-tomli@:1", when="^python@:3.6", type=("build", "run"))
