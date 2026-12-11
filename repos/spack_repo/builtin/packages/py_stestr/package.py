# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyStestr(PythonPackage):
    """A parallel Python test runner built around subunit."""

    homepage = "https://stestr.readthedocs.io/en/latest/"
    pypi = "stestr/stestr-2.5.1.tar.gz"

    license("Apache-2.0")

    version("4.2.1", sha256="b60495225fa783476252572adda29d33ae3706f95fc32564f78fb4e7c9e5df20")
    version("2.5.1", sha256="151479fdf2db9f5f492b5285f4696f2d38960639054835dbdcd4c0687122c0fd")

    depends_on("python@2.7:", type=("build", "run"))
    depends_on("py-setuptools", when="@:4.1", type="build")

    with when("@4.2:"):
        depends_on("python@3.8:", type=("build", "run"))
        depends_on("py-flit-core@3.12:3", type="build")
        depends_on("py-cliff@2.8.0:", type=("build", "run"))
        depends_on("py-python-subunit@1.4.0:", type=("build", "run"))
        depends_on("py-fixtures@3.0.0:", type=("build", "run"))
        depends_on("py-testtools@2.2.0:", type=("build", "run"))
        depends_on("py-pyyaml@3.10.0:", type=("build", "run"))
        depends_on("py-voluptuous@0.8.9:", type=("build", "run"))
        depends_on("py-tomlkit@0.11.6:", type=("build", "run"))
