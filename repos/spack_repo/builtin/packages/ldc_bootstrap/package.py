# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import platform

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class LdcBootstrap(CMakePackage, Package):
    """The LDC project aims to provide a portable D programming language
    compiler with modern optimization and code generation capabilities.

    LDC is fully Open Source; the parts of the code not taken/adapted from
    other projects are BSD-licensed (see the LICENSE file for details).

    Consult the D wiki for further information: https://wiki.dlang.org/LDC

    This compiler is used to bootstrap source builds of LDC.
    """

    homepage = "https://dlang.org/"
    url = "https://github.com/ldc-developers/ldc/releases/download/v0.17.4/ldc-0.17.4-src.tar.gz"

    build_system(
        conditional("generic", when="@1.43:"),
        conditional("cmake", when="@:0.17"),
        default="generic",
    )

    license("LGPL-2.1-or-later", when="@:0.17")
    license(
        "BSD-3-Clause AND BSL-1.0 AND ( Artistic-1.0 OR GPL-2.0-or-later ) AND NCSA AND MIT",
        when="@1.43:",
    )

    # The publisher's Alpine compilers are static and also run on GNU/Linux.
    bootstrap_checksums = {
        "x86_64": "734f1dbdcc5f6b478efb8c67e5bd7cd73c5c8f0023f45c696adba12618d8e510",
        "aarch64": "2ad9b985f66e05855cfd2581d7e9cf08d28c86afce02dbcd82aad531e0872979",
    }
    machine = platform.machine().lower()
    if platform.system() == "Linux" and machine in bootstrap_checksums:
        version(
            "1.43.0",
            sha256=bootstrap_checksums[machine],
            url=f"https://github.com/ldc-developers/ldc/releases/download/v1.43.0/ldc2-1.43.0-alpine-{machine}.tar.xz",
        )

    # This is the last version that does not require a D compiler to bootstrap
    version("0.17.4", sha256="48428afde380415640f3db4e38529345f3c8485b1913717995547f907534c1c3")

    with when("build_system=cmake"):
        depends_on("c", type="build")
        depends_on("cxx", type="build")
        depends_on("llvm@3.7:")
        depends_on("zlib-api")
        depends_on("libconfig")
        depends_on("curl")
        depends_on("libedit")
        depends_on("binutils")

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        # The code below relies on this function being executed after the
        # environment has been sanitized (because LD_LIBRARY_PATH is among
        # the variables that get unset)

        if self.spec.satisfies("build_system=cmake"):
            env.prepend_path("LD_LIBRARY_PATH", self.prefix.lib)

    def cmake_args(self):
        return ["-DBUILD_SHARED_LIBS:BOOL=ON"]

    def install(self, spec, prefix):
        install_tree(".", prefix)
