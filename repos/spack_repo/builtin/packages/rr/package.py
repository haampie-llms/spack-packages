# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Rr(CMakePackage):
    """Application execution recorder, player and debugger"""

    homepage = "https://rr-project.org/"
    url = "https://github.com/mozilla/rr/archive/4.5.0.tar.gz"

    version("5.10.0", sha256="af6677b51bcb034f60b47177a5ed9290605360e6a4a7d7e11365702c4f8cd296")
    version("4.5.0", sha256="19f28259c0aa562c9518ae51207377fa93071a7dc270a0738d8d39e45ae2b1c0")
    version("4.4.0", sha256="b2b24a3f67df47576126421746cd2942a458d2825faa76e8bb3ca43edffa03d3")
    version("4.3.0", sha256="46933cdd706d71c3de05b55937c85ee055c08e67e5c1e6a1278c7feb187ca37a")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("gdb")
    depends_on("git")
    depends_on("zlib-api")
    depends_on("capnproto", when="@5:")
    depends_on("zstd", when="@5.9:")
    depends_on("cmake@3.12:", type="build", when="@5.10:")
    depends_on("python@3:", type=("build", "run"), when="@5.3:")
    depends_on("pkgconfig", type="build")
    depends_on("py-pexpect", type="test")

    # rr needs architecture Nehalem and beyond, how can spack
    # test this?

    # Only 'Release' is supported at the moment
    variant(
        "build_type", default="Release", description="The build type to build", values=("Release",)
    )

    def patch(self):
        # because otherwise CMake would try and fail to set RPATH of
        # rr_exec_stub
        filter_file(
            r"^((install\(TARGETS|set\(RR_INSTALL_LIBS) .*)\s*rr_exec_stub",
            r"\1",
            "CMakeLists.txt",
        )
        # the headers of librrpage have to fit in one page, also with long rpaths
        filter_file(
            "set_target_properties(rrpage PROPERTIES LINKER_LANGUAGE C)",
            "set_target_properties(rrpage PROPERTIES LINKER_LANGUAGE C RULE_LAUNCH_LINK "
            '"env SPACK_RPATH_DIRS= SPACK_STORE_RPATH_DIRS=")',
            "CMakeLists.txt",
            string=True,
        )

    def cmake_args(self):
        return ["-Ddisable32bit=ON", self.define("BUILD_TESTS", self.run_tests)]

    @run_after("install")
    def install_stub(self):
        with working_dir(self.build_directory):
            mkdirp(self.prefix.bin)
            install("bin/rr_exec_stub", self.prefix.bin)
