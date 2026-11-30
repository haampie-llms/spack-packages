# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator

from spack.package import *


class Shaderc(CMakePackage):
    """Shader compilation libraries and the glslc command."""

    homepage = "https://github.com/google/shaderc"
    url = "https://github.com/google/shaderc/archive/refs/tags/v2026.4.tar.gz"

    license("Apache-2.0")

    version("2026.5", sha256="3fc77a44b18ab866009575675fb0cfd0c2953677d78d78e99b787f898c8b0d4b")
    version("2026.4", sha256="f06ce5bcca94e5df7f34e115743597d0ad2e13c5fe9213c67dc8c76031241947")

    generator("ninja", "make")
    depends_on("cmake@3.22.1:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("python@3:", type="build")

    # Upstream combines the object files of these exact source dependencies in libshaderc_combined.
    resource(
        name="glslang",
        url="https://github.com/KhronosGroup/glslang/archive/e1b562a8bed273a02f30b59b66a5d499793cede5.tar.gz",
        sha256="907174a24713c6202c146f164bf81783f1fbc79c8cb821a30f18f159eb980312",
        destination="third_party",
        placement={"": "glslang"},
        when="@=2026.4",
    )
    resource(
        name="spirv-headers",
        url="https://github.com/KhronosGroup/SPIRV-Headers/archive/04fd3caa1e8267e4d95c806cad901181728e1006.tar.gz",
        sha256="392f4801409aad9c4f1b77745f179952fd6264e4c8bd0fc1bc45dfa6807bf6d0",
        destination="third_party",
        placement={"": "spirv-headers"},
        when="@=2026.4",
    )
    resource(
        name="spirv-tools",
        url="https://github.com/KhronosGroup/SPIRV-Tools/archive/ef96ed763b43b59b33b31b362f09a02b729fa1c9.tar.gz",
        sha256="82c62146083fd558735a3171cf97cfc47903ca7d368482e87f94bd44883c0f00",
        destination="third_party",
        placement={"": "spirv-tools"},
        when="@=2026.4",
    )

    resource(
        name="glslang",
        url="https://github.com/KhronosGroup/glslang/archive/d1af4663be4afac702c852479b233a93272165b9.tar.gz",
        sha256="74806a9792383a064bff66be49fa205aaef241a13b4fb517ccb3a41b0a089413",
        destination="third_party",
        placement={"": "glslang"},
        when="@=2026.5",
    )
    resource(
        name="spirv-headers",
        url="https://github.com/KhronosGroup/SPIRV-Headers/archive/fb1379425b16e58dcbdda7be0f8604a7f5cdce78.tar.gz",
        sha256="392a1bdee677e72186fa1bebca50231bc66a3c266ea3288a8aec5f2ff61e0074",
        destination="third_party",
        placement={"": "spirv-headers"},
        when="@=2026.5",
    )
    resource(
        name="spirv-tools",
        url="https://github.com/KhronosGroup/SPIRV-Tools/archive/bae21b0eccf2959ae63addd37723403a30eb1070.tar.gz",
        sha256="a8dc95612d2d8f75b3b5a71030043f3bfb72e5038c446d6ca49a997b50482521",
        destination="third_party",
        placement={"": "spirv-tools"},
        when="@=2026.5",
    )

    def patch(self):
        dependency_setup = "third_party/CMakeLists.txt"
        filter_file(
            "set( SKIP_SPIRV_TOOLS_INSTALL ${SHADERC_SKIP_INSTALL} )",
            "set(SKIP_SPIRV_TOOLS_INSTALL ON)",
            dependency_setup,
            string=True,
        )
        filter_file(
            "set(GLSLANG_ENABLE_INSTALL $<NOT:${SKIP_GLSLANG_INSTALL}>)",
            "set(GLSLANG_ENABLE_INSTALL OFF)",
            dependency_setup,
            string=True,
        )

    def cmake_args(self):
        return [
            self.define("SHADERC_SKIP_TESTS", True),
            self.define("SHADERC_ENABLE_WERROR_COMPILE", False),
            self.define("ENABLE_GLSLANG_BINARIES", False),
            self.define("SPIRV_SKIP_EXECUTABLES", True),
        ]
