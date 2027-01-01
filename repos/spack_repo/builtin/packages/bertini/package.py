# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import cmake
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Bertini(AutotoolsPackage, CMakePackage):
    """Bertini is a general-purpose solver, written in C, that was created
    for research about polynomial continuation. It solves for the numerical
    solution of systems of polynomial equations using homotopy continuation."""

    homepage = "https://bertini.nd.edu/"
    url = "https://bertini.nd.edu/BertiniSource_v1.5.tar.gz"

    license("GPL-3.0-or-later")

    version("1.7", sha256="4ab961418ebfca15d98fd9a6f3a90e22f778402d5759a8e249016eea350a6d92")
    version("1.5", sha256="a9a68a96e180fe6a93ba1bc1d61f522784c9a053b049b2cbd98008b5b6deec3c")

    build_system(
        conditional("cmake", when="@1.7:"),
        conditional("autotools", when="@:1.6"),
        default="cmake",
    )

    variant("mpi", default=True, description="Compile in parallel")

    depends_on("c", type="build")  # generated

    with when("build_system=cmake"):
        depends_on("cmake@3.31:", type="build")

    depends_on("flex", type="build")
    depends_on("bison", type="build")
    depends_on("gmp")
    depends_on("mpfr")
    depends_on("mpi", when="+mpi")


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        return [
            self.define_from_variant("BUILD_PARALLEL", "mpi"),
            self.define("VERSIONED_INSTALL", False),
        ]
