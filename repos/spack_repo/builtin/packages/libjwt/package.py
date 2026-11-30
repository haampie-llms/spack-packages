# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import autotools, cmake
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Libjwt(AutotoolsPackage, CMakePackage):
    """libjwt JSON Web Token C Library"""

    homepage = "https://github.com/benmcollins/libjwt"
    git = "https://github.com/benmcollins/libjwt"
    url = "https://github.com/benmcollins/libjwt/archive/v1.12.0.tar.gz"

    maintainers("bollig")

    license("MPL-2.0")

    version(
        "3.8.0",
        sha256="47997a95451017efc17fe7ae1b348fc1afda125eb228bbb6d1c2ee8248ec8c28",
        url="https://github.com/benmcollins/libjwt/releases/download/v3.8.0/libjwt-3.8.0.tar.xz",
    )
    version("1.15.3", sha256="cb2fd95123689e7d209a3a8c060e02f68341c9a5ded524c0cd881a8cd20d711f")
    version("1.15.2", sha256="a366531ad7d5d559b1f8c982e7bc7cece7eaefacf7e91ec36d720609c01dc410")
    version("1.13.1", sha256="4df55ac89c6692adaf3badb43daf3241fd876612c9ab627e250dfc4bb59993d9")
    version("1.12.1", sha256="d29e4250d437340b076350e910e69fd5539ef8b92528d0306745cec0e343cc17")
    version("1.12.0", sha256="eaf5d8b31d867c02dde767efa2cf494840885a415a3c9a62680bf870a4511bee")

    depends_on("c", type="build")  # generated

    build_system("autotools", "cmake", default="cmake")
    conflicts("build_system=autotools", when="@3:")
    conflicts("build_system=cmake", when="@:1")

    with when("build_system=autotools"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        # Needs openssl at runtime to ensure we can generate keys.
        depends_on("openssl", type=("build", "run"))

    with when("@3.8: build_system=cmake"):
        depends_on("cmake@3.12:", type="build")
        depends_on("bash", type="build")
        depends_on("openssl@3:", type=("build", "link", "run"))
        depends_on("bats", type="test")
        depends_on("check@0.9.10:", type="test")
        depends_on("jq", type="test")

    depends_on("pkgconfig", type="build")
    depends_on("jansson")


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    def configure_args(self):
        return ["--without-examples"]


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        return [self.define("WITH_TESTS", self.pkg.run_tests)]
