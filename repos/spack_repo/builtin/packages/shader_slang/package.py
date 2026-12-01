# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class ShaderSlang(CMakePackage):
    """The Slang shader language compiler and its command-line tools."""

    homepage = "https://shader-slang.org/"
    git = "https://github.com/shader-slang/slang.git"

    license("Apache-2.0 WITH LLVM-exception")

    version("2026.23.1", commit="2cce5d213fa58ffe76336bd99a29a209e4ad1843", submodules=True)

    depends_on("cmake@3.22:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("python@3:", type="build")

    requires("platform=linux")

    def cmake_args(self):
        return [
            self.define("SLANG_VERSION_NUMERIC", self.version),
            self.define("SLANG_VERSION_FULL", self.version),
            self.define("SLANG_ENABLE_GFX", False),
            self.define("SLANG_ENABLE_SLANG_RHI", False),
            self.define("SLANG_ENABLE_TESTS", False),
            self.define("SLANG_ENABLE_EXAMPLES", False),
            self.define("SLANG_ENABLE_CUDA", False),
            self.define("SLANG_ENABLE_OPTIX", False),
            self.define("SLANG_ENABLE_NVAPI", False),
            self.define("SLANG_ENABLE_XLIB", False),
            self.define("SLANG_ENABLE_AFTERMATH", False),
            self.define("SLANG_ENABLE_DXIL", False),
            self.define("SLANG_EXCLUDE_DAWN", True),
            self.define("SLANG_EXCLUDE_TINT", True),
            self.define("SLANG_SLANG_LLVM_FLAVOR", "DISABLE"),
            self.define("SLANG_INSTALL_USER_SKILLS", "OFF"),
            self.define("FETCHCONTENT_FULLY_DISCONNECTED", True),
        ]
