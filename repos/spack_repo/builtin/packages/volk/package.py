# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Volk(CMakePackage):
    """VOLK is the Vector-Optimized Library of Kernels. It is a
    library that contains kernels of hand-written SIMD code for
    different mathematical operations. Since each SIMD architecture
    can be very different and no compiler has yet come along to handle
    vectorization properly or highly efficiently, VOLK approaches the
    problem differently.

    For each architecture or platform that a developer wishes to
    vectorize for, a new proto-kernel is added to VOLK. At runtime,
    VOLK will select the correct proto-kernel. In this way, the users
    of VOLK call a kernel for performing the operation that is
    platform/architecture agnostic. This allows us to write portable
    SIMD code."""

    homepage = "https://github.com/gnuradio/volk"
    url = "https://github.com/gnuradio/volk/archive/v2.3.0.tar.gz"

    maintainers("aweits")

    license("GPL-3.0-or-later", when="@:2.5.0")
    license("GPL-3.0-or-later AND LGPL-3.0-or-later", when="@2.5.1:2.5.2")
    license("LGPL-3.0-or-later", when="@3:")

    version(
        "3.3.0",
        sha256="89d11c8c8d4213b1b780354cfdbda1fed0c0b65c82847e710638eb3e21418628",
        url="https://github.com/gnuradio/volk/releases/download/v3.3.0/volk-3.3.0.tar.gz",
    )
    version("2.3.0", sha256="f42c928f561b128acfe4adb21227e4a62a3f6ab8103592fc3233765ff326d5fc")

    # fmt 12.2 no longer includes fmt/format.h via fmt/core.h.
    patch(
        "https://github.com/gnuradio/volk/commit/"
        "5620097efb4a70620259000d27918dee1d03ee1e.patch?full_index=1",
        sha256="18e6515ce4932f93bb3e8855c16a411a4de61a6006c7a12d1ac342d5174d08ba",
        when="@=3.3.0",
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("cmake@3.8:", type="build")
    depends_on("cmake@3.10:", when="@3.2:", type="build")
    depends_on("cmake@3.22:", when="@3.3:", type="build")
    depends_on("fmt", when="@3.3:")
    depends_on("python@3.4:", type=("build", "run"))
    depends_on("py-mako@0.4.2:", type=("build", "run"))

    def cmake_args(self):
        if self.spec.satisfies("@3.3:"):
            return [
                self.define("ENABLE_STATIC_LIBS", False),
                self.define("FETCHCONTENT_FULLY_DISCONNECTED", True),
                self.define("CMAKE_DISABLE_FIND_PACKAGE_CpuFeatures", True),
            ]
        return []
