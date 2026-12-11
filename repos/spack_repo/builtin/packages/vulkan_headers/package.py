# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class VulkanHeaders(CMakePackage):
    """Vulkan API headers and registry."""

    homepage = "https://github.com/KhronosGroup/Vulkan-Headers"
    url = "https://github.com/KhronosGroup/Vulkan-Headers/archive/refs/tags/vulkan-sdk-1.4.363.0.tar.gz"

    license("Apache-2.0 OR MIT")

    version("1.4.363.0", sha256="4a078be12bef21cfebc09d878b77a63cff9d68f899254a0b00d0e37ef73e7f7e")

    depends_on("cmake@3.22.1:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")

    def cmake_args(self):
        return [self.define("VULKAN_HEADERS_ENABLE_TESTS", self.run_tests)]
