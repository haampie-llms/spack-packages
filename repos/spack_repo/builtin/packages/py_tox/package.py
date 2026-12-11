# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTox(PythonPackage):
    """tox is a generic virtualenv management and test command line tool."""

    homepage = "https://tox.readthedocs.org/"
    pypi = "tox/tox-3.14.2.tar.gz"

    license("MIT")

    version("4.68.0", sha256="a095223adfe4aa5acad5eafe9b18852fad2bcd28eb24e5ecf31bd3427198e80a")
    version("4.67.17", sha256="8b170aa8d97cd3020f221fb876902aa70878b9fcbdbd1440ab3a33502b6c4d4e")
    version("3.14.2", sha256="7efd010a98339209f3a8292f02909b51c58417bfc6838ab7eca14cf90f96117a")

    with when("@:3"):
        depends_on("python@2.7:2.8,3.5:", type=("build", "run"))
        depends_on("py-setuptools", type=("build", "run"))
        depends_on("py-importlib-metadata@1.1.0:", when="^python@:3.7", type=("build", "run"))
        depends_on("py-packaging@14:", type=("build", "run"))
        depends_on("py-pluggy@0.12.0:0", type=("build", "run"))
        depends_on("py-py@1.4.17:1", type=("build", "run"))
        depends_on("py-six@1.0.0:1", type=("build", "run"))
        depends_on("py-virtualenv@16.0.0:", type=("build", "run"))
        depends_on("py-toml@0.9.4:", type=("build", "run"))
        depends_on("py-filelock@3.0.0:3", type=("build", "run"))

    with when("@4.67.17:"):
        depends_on("python@3.11:", type=("build", "run"))
        with default_args(type="build"):
            depends_on("py-docutils@0.21:")
            depends_on("py-hatch-fancy-pypi-readme@25.1:")
            depends_on("py-hatch-vcs@0.5:")
            depends_on("py-hatchling@1.29:")
            depends_on("py-python-sbom@0.1.2: build_backend=hatch")
        with default_args(type=("build", "run")):
            depends_on("py-cachetools@7.0.3:")
            depends_on("py-colorama@0.4.6:")
            depends_on("py-filelock@3.25:")
            depends_on("py-packaging@26:")
            depends_on("py-platformdirs@4.9.4:")
            depends_on("py-pluggy@1.6:")
            depends_on("py-pyproject-api@1.10:", when="@:4.67")
            depends_on("py-pyproject-api@1.12:", when="@4.68:")
            depends_on("py-python-discovery@1.9:")
            depends_on("py-tomli-w@1.2:")
            depends_on("py-typing-extensions@4.15:", when="^python@:3.12")
            depends_on("py-virtualenv@21.1:")
