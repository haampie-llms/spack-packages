# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Heaptrack(CMakePackage):
    """Heaptrack is a heap memory profiler that traces all memory allocations
    and annotates these events with stack traces.
    """

    homepage = "https://github.com/KDE/heaptrack"
    url = "https://github.com/KDE/heaptrack/archive/v1.1.0.tar.gz"

    license("BSD-3-Clause")

    version("1.5.0", sha256="44e6aefc13460556acced7192bf3600605cd7a5f3a46e670c3127aeae97e19dd")
    version("1.3.0", sha256="794b067772f4e4219bb7b6ff1bc1b2134b1b242e748a2cc5c47626040c631956")
    version("1.1.0", sha256="bd247ac67d1ecf023ec7e2a2888764bfc03e2f8b24876928ca6aa0cdb3a07309")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("boost@1.41: +program_options+exception+filesystem+system+iostreams+container")
    # boost_system is header-only since 1.89, but CMakeLists.txt asks for the library
    depends_on("boost@:1.88", when="@:1.5")
    depends_on("cmake@2.8.9:", type="build")
    depends_on("elfutils")
    depends_on("libunwind")
    depends_on("zlib-api")
    depends_on("zstd")

    # Fix C compatibility of libunwind probes
    patch(
        "https://github.com/KDE/heaptrack/commit/c6c45f3455a652c38aefa402aece5dafa492e8ab.patch?full_index=1",
        sha256="9a9e91133a7b197f4b8c9cec5fbdcdc1ad9439af694501922cd5a68fecd6d3b2",
        when="@1.5.0",
    )

    def cmake_args(self):
        spec = self.spec

        cmake_args = [
            "-DBOOST_ROOT={0}".format(spec["boost"].prefix),
            "-DBOOST_LIBRARY_DIR={0}".format(spec["boost"].prefix.lib),
            "-DBOOST_INCLUDE_DIR={0}".format(spec["boost"].prefix.include),
            "-DBOOST_NO_SYSTEM_PATHS:BOOL=ON",
            "-DBoost_NO_BOOST_CMAKE:BOOL=ON",
        ]
        return cmake_args
