# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyWigners(PythonPackage):
    """Computes Wigner 3j coefficients and Clebsch-Gordan coefficients"""

    homepage = "https://github.com/Luthaf/wigners"
    pypi = "wigners/wigners-0.3.1.tar.gz"

    maintainers("luthaf", "RMeli", "HaoZeke")

    license("Apache-2.0 OR MIT", checked_by="RMeli")

    version("0.4.1", sha256="df356a0bbfb2bbcd44f4d0d03e2e901bf1cd23f9a8715ddcf5ec06da87bec18b")
    version("0.3.1", sha256="90882e69208a830140a244645e39d4c3a84b8db1a4feb926ba29d0cc374ac149")

    # The release sdist omits the lockfile needed to reproduce the Cargo build.
    patch("cargo-lock.patch", when="@0.4.1")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # pyproject.toml
    depends_on("python@3.10:", type=("build", "run"), when="@0.4.1:")
    depends_on("py-setuptools@77:", type="build")
    depends_on("py-packaging", type="build")

    depends_on("py-numpy", type=("build", "run"))

    # setup.py
    depends_on("rust")
    depends_on("rust@1.74:", when="@0.4.1:")

    def patch(self):
        if self.spec.satisfies("@=0.4.1"):
            filter_file(
                '"cargo", "build", "--release"',
                '"cargo", "build", "--release", "--locked"',
                "setup.py",
                string=True,
            )
